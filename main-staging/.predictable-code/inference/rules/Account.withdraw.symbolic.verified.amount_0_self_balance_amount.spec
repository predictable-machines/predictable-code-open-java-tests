rule "account_withdraw_ensures_amount_0_self_balance_amount"
  tier: pure
  effect: pure
  given:
  when: call precondition "amount <= 0 || self.balance >= amount"
  then:
  contracts:
    pre: call ensures "amount <= 0 || self.balance >= amount"
  examples: