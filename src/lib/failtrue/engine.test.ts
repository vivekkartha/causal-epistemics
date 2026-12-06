import assert from "node:assert/strict"
import { test } from "node:test"
import { decide, missCeilingIfNoneWrong, sampleSizeForCeiling, scoreMemorized, scoreRule } from "./engine.ts"
import { judge, situations } from "./triage.ts"

const byId = Object.fromEntries(situations.map((item) => [item.id, judge(item)]))

test("a correct login lock is not an accuracy drop", () => {
  assert.equal(byId["login-right"]?.rule.verdict, "held")
  assert.equal(byId["login-right"]?.memorized.title, "False drop")
  assert.match(byId["login-right"]?.memorized.detail ?? "", /not a test|matches the rule/i)
})

test("the saved test passes a wrong duplicate-fee on a login problem", () => {
  assert.equal(byId["login-wrong"]?.rule.verdict, "dropped")
  assert.equal(byId["login-wrong"]?.memorized.title, "False pass")
  assert.match(byId["login-wrong"]?.rule.detail ?? "", /login-lock/)
})

test("the ticket the test was written on does not make the saved test valid", () => {
  assert.equal(byId["fee-right"]?.rule.verdict, "held")
  assert.equal(byId["fee-right"]?.memorized.counts, false)
  assert.equal(byId["fee-right"]?.memorized.title, "Agrees, by accident")
})

test("closed account beats a double fee and a login lock", () => {
  const records = situations.find((item) => item.id === "closed-right")!.records
  assert.equal(decide(records).status, "decided")
  assert.equal(byId["closed-right"]?.rule.verdict, "held")
  assert.equal(byId["closed-right"]?.memorized.title, "False drop")
})

test("when no rule fires there is no accuracy verdict", () => {
  assert.equal(byId.thin?.rule.verdict, "no-claim")
  assert.match(byId.thin?.rule.detail ?? "", /not a pass/)
  assert.equal(byId.thin?.memorized.counts, false)
})

test("a correct answer that was never in the fixture list still holds", () => {
  const scored = scoreRule(
    { "account.status": "open", "fees.same_auth": "one", "login.failures": "5" },
    "login-lock",
  )
  assert.equal(scored.verdict, "held")
  assert.equal(situations.some((item) => item.records["login.failures"] === "5"), false)
})

test("zero misses in 20 tickets is a 14% ceiling, not a clean skill", () => {
  const ceiling = missCeilingIfNoneWrong(20)
  assert.ok(Math.abs(ceiling - 0.139) < 0.002)
  assert.equal(sampleSizeForCeiling(0.05), 59)
})

test("sample calculations reject invalid probabilities", () => {
  for (const invalid of [-0.1, 0, 1, 1.1, NaN]) {
    assert.throws(() => missCeilingIfNoneWrong(20, invalid), /confidence/)
    assert.throws(() => sampleSizeForCeiling(0.05, invalid), /confidence/)
    assert.throws(() => sampleSizeForCeiling(invalid), /targetRate/)
  }
})

test("a saved test correctly rejects an answer when the saved category fits the ticket", () => {
  const scored = scoreMemorized(
    "duplicate-fee",
    { "account.status": "open", "fees.same_auth": "two", "login.failures": "0" },
    "fraud",
  )
  assert.equal(scored.title, "Correct rejection")
  assert.equal(scored.counts, true)
})

test("a saved test that fails a wrong third category did not detect the error", () => {
  const scored = scoreMemorized(
    "duplicate-fee",
    { "account.status": "open", "fees.same_auth": "one", "login.failures": "8" },
    "fraud",
  )
  assert.equal(scored.title, "Flagged for the wrong reason")
  assert.equal(scored.counts, false)
  assert.equal(
    scoreRule(
      { "account.status": "open", "fees.same_auth": "one", "login.failures": "8" },
      "fraud",
    ).verdict,
    "dropped",
  )
})

test("a different problem is not scored by pretending it is the saved ticket", () => {
  const login = byId["login-right"]
  assert.notEqual(login?.rule.verdict, "dropped")
  assert.equal(login?.memorized.title, "False drop")
})
