rule "account_withdraw_guard_illegalstateexception_insufficient_funds"
  tier: pure
  effect: pure
  given:
  when: balance < amount
  then:
    throw "IllegalStateException: Insufficient funds"
  examples:
    example "guard trips":
      inputs:
      expected: error "IllegalStateException: Insufficient funds"