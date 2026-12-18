rule "bank_getAccount_guard_illegalargumentexception_unknown_account"
  tier: pure
  effect: pure
  given:
  when: account == null
  then:
    throw "IllegalArgumentException: Unknown account:"
  examples:
    example "guard trips":
      inputs:
      expected: error "IllegalArgumentException: Unknown account:"