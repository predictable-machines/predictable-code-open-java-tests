rule "account_deposit_guard_illegalargumentexception_deposit_must_be_positive"
  tier: pure
  effect: pure
  given:
  when: amount <= 0
  then:
    throw "IllegalArgumentException: Deposit must be positive"
  examples:
    example "guard trips":
      inputs:
      expected: error "IllegalArgumentException: Deposit must be positive"