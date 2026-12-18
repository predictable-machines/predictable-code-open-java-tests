rule "bank_createAccount_ensures_self_accounts_containskey_id"
  tier: pure
  effect: pure
  given:
  when: call precondition "!(self.accounts.containsKey(id))"
  then:
  contracts:
    pre: call ensures "!(self.accounts.containsKey(id))"
  examples: