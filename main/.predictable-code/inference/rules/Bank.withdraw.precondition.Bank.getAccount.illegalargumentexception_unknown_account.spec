rule "bank_withdraw_inherits_Bank_getAccount_illegalargumentexception_unknown_account"
  tier: pure
  effect: pure
  given:
  when: call getAccount_would_throw "IllegalArgumentException: Unknown account:"
  then:
    throw "IllegalArgumentException: Unknown account:"
  examples:
    example "caller hits Bank.getAccount guard":
      inputs:
      expected: error "IllegalArgumentException: Unknown account:"