# Dependency Isolation and Mocking

Mock only at **true system boundaries**. Mocking internal modules couples tests to implementation details and creates brittle test suites that break during refactoring.

Consult [dependencies-and-verification.md](../../code-structure-review/references/dependencies-and-verification.md) for shared dependency definitions (optional if installed standalone).

---

## 1. Dependency Classification & Substitution Strategy

| Dependency Category | Examples | Substitution Strategy | What it catches / misses |
| --- | --- | --- | --- |
| **In-process** | Domain models, calculators, pure helpers, state machines | **Never mock.** Test directly through public interfaces. | Exercises real logic and invariants. |
| **Local-substitutable** | Database engines, local filesystem, in-memory caches | **Prefer stand-ins over mocks.** Use SQLite in-memory, test containers, or temp directories. | Catches schema mismatches, SQL syntax, and constraint violations; misses production concurrency and storage-engine nuances. |
| **Remote but owned** | Internal microservices, message queues owned by the team | **Use test adapters or consumer-driven contracts.** Do not mock wire transport if contract safety is at risk. | Verifies protocol mapping; misses network latency and partial partition failure. |
| **True external** | Stripe, SendGrid, AWS S3, clock/time, random generators | **Mock at the boundary adapter/port.** Keep mocks behind domain-specific interfaces. | Isolates nondeterminism and external billing; does not verify third-party contract stability. |

---

## 2. Rules for Test Doubles

### Never mock internal collaborators
If two classes or functions belong to your codebase or the same module, run them together.
```typescript
// BAD: Mocking an internal domain validator
test("order placement rejects invalid address", async () => {
  const mockValidator = { validate: jest.fn().mockReturnValue(false) };
  const service = new OrderService(mockValidator);
  await expect(service.placeOrder(order)).rejects.toThrow();
  expect(mockValidator.validate).toHaveBeenCalledWith(order.address);
});

// GOOD: Exercise real validation logic through the public seam
test("order placement rejects invalid address", async () => {
  const service = createOrderService(); // Uses real AddressValidator
  await expect(service.placeOrder({ ...order, address: "invalid" })).rejects.toThrow("Invalid postal address");
});
```

### Don't assert on call counts or argument inspection when state/result is observable
Assert on outcomes, returned values, or durable state, not on the machinery used to achieve them.
```typescript
// BAD: Asserting on call counts and private argument formats
expect(mockPaymentClient.charge).toHaveBeenCalledTimes(1);
expect(mockPaymentClient.charge).toHaveBeenCalledWith(expect.objectContaining({ amount_in_cents: 1000 }));

// GOOD: Asserting on observable business outcome
const result = await checkout(cart, validPayment);
expect(result.status).toBe("confirmed");
expect(result.chargeId).toBeDefined();
```

---

## 3. Designing for Mockability

When interacting with True External dependencies, design boundaries for clear substitution:

### 1. Dependency Injection at the Composition Root
Pass external capability ports in rather than hardcoding external clients inside business logic:

```typescript
// GOOD: Easy to substitute at system boundary
export function createOrderService(paymentGateway: PaymentGateway, clock: Clock) {
  return {
    async placeOrder(cart: Cart): Promise<OrderResult> {
      const charge = await paymentGateway.charge(cart.total);
      return { id: generateId(), chargedAt: clock.now(), chargeId: charge.id };
    }
  };
}

// BAD: Hardcoded external client inside business logic
export function placeOrder(cart: Cart) {
  const stripe = new StripeClient(process.env.STRIPE_KEY); // Cannot substitute in tests
  return stripe.charge(cart.total);
}
```

### 2. Prefer Domain SDK Interfaces over Generic Fetchers
Create explicit methods for specific operations instead of one generic function with conditional logic:

```typescript
// GOOD: Cohesive operations with typed contracts
interface PaymentGateway {
  charge(amount: Money): Promise<ChargeReceipt>;
  refund(chargeId: string, amount: Money): Promise<RefundReceipt>;
}

// BAD: Generic fetcher requiring conditional mock branches
interface HttpTransport {
  request(method: string, url: string, body?: any): Promise<any>;
}
```

The domain SDK approach ensures:
- Mocks return predictable, strongly typed domain values.
- Test setup does not require mimicking URL routing or HTTP header handling.
- Tests remain readable and focus on business consequences.

