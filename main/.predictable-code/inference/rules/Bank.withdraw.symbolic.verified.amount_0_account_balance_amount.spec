rule "bank_withdraw_ensures_amount_0_account_balance_amount"
  tier: pure
  effect: pure
  given:
  when: call precondition "amount <= 0 || account.balance >= amount"
  then:
  contracts:
    pre: call ensures "amount <= 0 || account.balance >= amount"
  examples: