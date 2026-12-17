rule "account_withdraw_ensures_amount_0"
  tier: pure
  effect: pure
  given:
  when: call precondition "amount > 0"
  then:
  contracts:
    pre: call ensures "amount > 0"
  examples: