rule "account_constructor_guard_illegalargumentexception_initial_balance_must_be_non_negative"
  tier: pure
  effect: pure
  given:
  when: initialBalance < 0
  then:
    throw "IllegalArgumentException: Initial balance must be non-negative"
  examples:
    example "guard trips":
      inputs:
      expected: error "IllegalArgumentException: Initial balance must be non-negative"