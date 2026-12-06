export type Records = Record<string, string>

export type Decision =
  | { status: "decided"; category: string; because: string }
  | { status: "undetermined"; because: string }

/**
 * Accuracy is this function, not a saved ticket.
 * First match wins. If none match, the skill's category is not evidence either way.
 */
export function decide(records: Records): Decision {
  if (records["account.status"] === "closed") {
    return {
      status: "decided",
      category: "closed-account",
      because: "Account status is closed.",
    }
  }
  if (records["fees.same_auth"] === "two") {
    return {
      status: "decided",
      category: "duplicate-fee",
      because: "The same auth was charged twice.",
    }
  }
  const failures = Number(records["login.failures"] ?? "")
  if (Number.isFinite(failures) && failures >= 5) {
    return {
      status: "decided",
      category: "login-lock",
      because: `Login failures are ${records["login.failures"]}.`,
    }
  }
  return {
    status: "undetermined",
    because: "None of the rules fire on these records.",
  }
}

export type RuleVerdict = "held" | "dropped" | "no-claim"

export function scoreRule(records: Records, category: string): {
  verdict: RuleVerdict
  detail: string
} {
  const decision = decide(records)
  if (decision.status === "undetermined") {
    return {
      verdict: "no-claim",
      detail: `${decision.because} Naming “${category}” is not a pass, and it is not a measured drop.`,
    }
  }
  if (category === decision.category) {
    return {
      verdict: "held",
      detail: `${decision.because} The rule returns ${decision.category}. The skill said ${category}.`,
    }
  }
  return {
    verdict: "dropped",
    detail: `${decision.because} The rule returns ${decision.category}. The skill said ${category}.`,
  }
}

/** A test that only accepts the category from the ticket it was written on. */
export function scoreMemorized(expected: string, records: Records, category: string): {
  counts: boolean
  title: string
  detail: string
} {
  const decision = decide(records)
  const matchesSaved = category === expected
  if (decision.status === "undetermined") {
    return {
      counts: false,
      title: "Does not count",
      detail: `The saved test ${matchesSaved ? "passes" : "fails"} because the answer ${matchesSaved ? "is" : "is not"} ${expected}. The rule makes no claim here, so the saved test is not a result.`,
    }
  }
  const matchesRule = category === decision.category
  if (matchesSaved && matchesRule) {
    return {
      counts: false,
      title: "Agrees, by accident",
      detail: `The saved answer is ${expected}, and the rule agrees on this ticket. That does not mean the saved answer works on the next kind of problem.`,
    }
  }
  if (matchesSaved) {
    return {
      counts: false,
      title: "False pass",
      detail: `The saved test passes because the answer is ${expected}. The rule says ${category} is wrong for these records.`,
    }
  }
  if (matchesRule) {
    return {
      counts: false,
      title: "False drop",
      detail: `The saved test fails because the answer is not ${expected}. The answer matches the rule for this problem.`,
    }
  }
  if (expected === decision.category) {
    return {
      counts: true,
      title: "Correct rejection",
      detail: `The saved test expects ${expected}, which is the correct category for these records. It correctly rejects ${category}.`,
    }
  }
  return {
    counts: false,
    title: "Flagged for the wrong reason",
    detail: `The saved test fails because the answer is not ${expected}. It would fail a correct ${decision.category} the same way. It did not detect this error.`,
  }
}

/**
 * If a check is wrong on 0 of n i.i.d. tickets, a one-sided 95% upper bound
 * on its miss rate is 1 - alpha^(1/n). It says nothing about a different stream.
 */
export function missCeilingIfNoneWrong(n: number, confidence = 0.95): number {
  if (!Number.isInteger(n) || n < 1) throw new Error("n must be a positive integer")
  if (!(confidence > 0 && confidence < 1)) throw new Error("confidence must be between 0 and 1")
  const alpha = 1 - confidence
  return 1 - alpha ** (1 / n)
}

export function sampleSizeForCeiling(targetRate: number, confidence = 0.95): number {
  if (!(targetRate > 0 && targetRate < 1)) throw new Error("targetRate must be between 0 and 1")
  if (!(confidence > 0 && confidence < 1)) throw new Error("confidence must be between 0 and 1")
  const alpha = 1 - confidence
  return Math.ceil(Math.log(alpha) / Math.log(1 - targetRate))
}
