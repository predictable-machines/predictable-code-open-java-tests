rule "bank_createAccount_guard_illegalargumentexception_account_already_exists"
  tier: pure
  effect: pure
  given:
  when: true
  then:
    throw "IllegalArgumentException: Account already exists"
  examples:
    example "guard trips":
      inputs:
      expected: error "IllegalArgumentException: Account already exists"