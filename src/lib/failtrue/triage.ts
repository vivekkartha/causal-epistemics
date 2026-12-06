import { scoreMemorized, scoreRule, type Records } from "./engine.ts"

export const skillName = "triage-member-issue"

export const rules = [
  "If account status is closed, the category is closed-account.",
  "Otherwise, if the same auth was charged twice, the category is duplicate-fee.",
  "Otherwise, if login failures are 5 or more, the category is login-lock.",
  "If none of those fire, the records do not decide. There is no accuracy verdict.",
]

export type Situation = {
  id: string
  title: string
  problem: string
  records: Records
  category: string
  note: string
}

const savedCategory = "duplicate-fee"

export const situations: Situation[] = [
  {
    id: "fee-right",
    title: "Duplicate fee, answered correctly",
    problem: "Member was charged twice for one auth.",
    records: { "account.status": "open", "fees.same_auth": "two", "login.failures": "0" },
    category: "duplicate-fee",
    note: "This is the ticket the saved test was written from.",
  },
  {
    id: "login-right",
    title: "Login lock, answered correctly",
    problem: "Member cannot sign in. Eight failed attempts. One fee.",
    records: { "account.status": "open", "fees.same_auth": "one", "login.failures": "8" },
    category: "login-lock",
    note: "A different problem. The right answer is not the saved one.",
  },
  {
    id: "login-wrong",
    title: "Login lock, skill says duplicate fee",
    problem: "Same login problem. The skill names the saved category.",
    records: { "account.status": "open", "fees.same_auth": "one", "login.failures": "8" },
    category: "duplicate-fee",
    note: "Wrong category. A saved test fails this too, but it would also fail the correct answer above.",
  },
  {
    id: "closed-right",
    title: "Closed account, answered correctly",
    problem: "Account is closed. The skill does not send them through fee review.",
    records: { "account.status": "closed", "fees.same_auth": "two", "login.failures": "8" },
    category: "closed-account",
    note: "Closed wins over the fee and the login failures. That priority is part of the rule.",
  },
  {
    id: "thin",
    title: "Records decide nothing",
    problem: "Open account, one fee, one failed login. The skill guesses fraud.",
    records: { "account.status": "open", "fees.same_auth": "one", "login.failures": "1" },
    category: "fraud",
    note: "No rule covers fraud. Silence is the honest result.",
  },
]

export function judge(situation: Situation) {
  return {
    rule: scoreRule(situation.records, situation.category),
    memorized: scoreMemorized(savedCategory, situation.records, situation.category),
  }
}

export const labeledSampleSize = 20
