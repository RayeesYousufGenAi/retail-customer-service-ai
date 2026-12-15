# Interview Preparation — `retail-customer-service-ai`

- **Category:** Ecommerce and Retail Operations
- **Target Role:** Retail & Customer Service Expert
- **Architecture:** Deterministic return-window, damaged-goods, and approval-threshold policy.
- **Key Design Decision:** Ensuring damaged-in-transit overrides final-sale restrictions while flagging >$250 refunds for approval.
- **Testing & Quality:** Automated unit/integration tests run offline without paid API keys (`2/2` passing).
- **Limitations:** Baseline deterministic heuristics are designed for reproducible benchmarking and should be paired with human expert review in production.
- **Common Interview Question:** *How would you extend `retail-customer-service-ai` for production scale?* Add persistent storage (PostgreSQL), async worker queues, configurable rubric weights, and human-in-the-loop audit logs.
