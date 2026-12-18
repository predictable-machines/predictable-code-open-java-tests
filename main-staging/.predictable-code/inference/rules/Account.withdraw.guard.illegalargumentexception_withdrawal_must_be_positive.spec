rule "account_withdraw_guard_illegalargumentexception_withdrawal_must_be_positive"
  tier: pure
  effect: pure
  given:
  when: amount <= 0
  then:
    throw "IllegalArgumentException: Withdrawal must be positive"
  examples:
    example "guard trips":
      inputs:
      expected: error "IllegalArgumentException: Withdrawal must be positive"