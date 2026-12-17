rule "bank_transfer_ensures_amount_0_from_balance_amount"
  tier: pure
  effect: pure
  given:
  when: call precondition "amount <= 0 || from.balance >= amount"
  then:
  contracts:
    pre: call ensures "amount <= 0 || from.balance >= amount"
  examples: