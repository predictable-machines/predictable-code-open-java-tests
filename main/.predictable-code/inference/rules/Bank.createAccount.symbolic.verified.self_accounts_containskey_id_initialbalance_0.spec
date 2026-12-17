rule "bank_createAccount_ensures_self_accounts_containskey_id_initialbalance_0"
  tier: pure
  effect: pure
  given:
  when: call precondition "self.accounts.containsKey(id) || initialBalance >= 0"
  then:
  contracts:
    pre: call ensures "self.accounts.containsKey(id) || initialBalance >= 0"
  examples: