rule "account_constructor_ensures_initialbalance_0"
  tier: pure
  effect: pure
  given:
  when: call precondition "initialBalance >= 0"
  then:
  contracts:
    pre: call ensures "initialBalance >= 0"
  examples: