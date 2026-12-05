# Test Design and Quality Contracts

Every test must protect an observable contract without coupling to internal structure.
Use this reference to structure tests across three contract tiers, avoid anti-patterns,
and evaluate test health.

---

## 1. The Three Quality Contract Tiers

### Tier 1: Business Invariants & Acceptance Tests
**Goal:** Verify domain facts, business rules, and state transitions through public seams.
**Ownership:** Derived directly from `minimal-domain-modeling`. Frozen under the *Test Immutability Gate*.

```typescript
// GOOD: Protects a business invariant (an order cannot be paid twice)
test("cannot pay an already paid order", async () => {
  const order = await placeOrder({ items: [{ sku: "A", qty: 1 }] });
  await payOrder(order.id, validPayment);

  // Attempt second payment
  await expect(payOrder(order.id, validPayment)).rejects.toThrow(
    OrderAlreadyPaidError
  );
  
  const current = await getOrder(order.id);
  expect(current.status).toBe("paid");
  expect(current.paymentAttempts).toHaveLength(1);
});
```

### Tier 2: System Property Tests
**Goal:** Verify reliability and consistency guarantees under stress, failure, or repetition.
**Ownership:** Derived from `software-design` (error semantics, concurrency, state machines).

```typescript
// GOOD: Protects idempotency property under retry
test("retrying duplicate payment webhook does not produce duplicate credit", async () => {
  const account = await createAccount();
  const event = { eventId: "evt_123", accountId: account.id, amount: 50 };

  // Fire webhook twice
  await handlePaymentWebhook(event);
  await handlePaymentWebhook(event);

  const updatedAccount = await getAccount(account.id);
  expect(updatedAccount.balance).toBe(50); // Not 100
});

// GOOD: Protects atomic rollback property
test("order placement failure rolls back reserved inventory", async () => {
  const failingGateway = { charge: async () => { throw new NetworkTimeoutError(); } };
  const service = createOrderService({ paymentGateway: failingGateway });

  await expect(service.checkout(cart)).rejects.toThrow(CheckoutFailedError);

  const inventory = await getInventory(product.sku);
  expect(inventory.availableQuantity).toBe(initialStock); // Not decremented
});
```

### Tier 3: Implementation Verification Tests
**Goal:** Verify algorithms, boundary parsing, converters, and data mapping.
**Ownership:** Engineering and agent tests. Can be adjusted when internal algorithms change.

```typescript
// GOOD: Verifies complex parser boundary conditions using worked literals
test("parses ISO 8601 duration string into seconds", () => {
  expect(parseDuration("PT1H30M")).toBe(5400);
  expect(parseDuration("PT0S")).toBe(0);
});

test("rejects invalid duration format with descriptive error", () => {
  expect(() => parseDuration("INVALID")).toThrow(InvalidDurationFormatError);
});
```

---

## 2. Good Tests vs Bad Tests

### A. Observable Behavior vs Implementation Coupling

```typescript
// BAD: Coupled to internal collaborator and call sequence
test("checkout calls paymentService.process", async () => {
  const mockPayment = jest.mock(paymentService);
  await checkout(cart, payment);
  expect(mockPayment.process).toHaveBeenCalledWith(cart.total);
});

// GOOD: Verifies caller-observable outcome
test("checkout transitions cart to confirmed order", async () => {
  const result = await checkout(cart, paymentMethod);
  expect(result.status).toBe("confirmed");
  expect(result.orderId).toBeDefined();
});
```

### B. Interface Verification vs Side-Channel Probing

```typescript
// BAD: Bypasses public interface to query raw database rows
test("createUser saves to database", async () => {
  await createUser({ name: "Alice" });
  const row = await db.query("SELECT * FROM users WHERE name = ?", ["Alice"]);
  expect(row).toBeDefined();
});

// GOOD: Verifies retrieval through the established public seam
test("createUser makes user retrievable via repository", async () => {
  const user = await createUser({ name: "Alice" });
  const retrieved = await getUser(user.id);
  expect(retrieved.name).toBe("Alice");
});
```

### C. Independent Truth vs Tautology

```typescript
// BAD: Assertion recalculates expected value using the same logic as production code
test("calculateTotal sums line items", () => {
  const items = [{ price: 10 }, { price: 5 }];
  const expected = items.reduce((sum, i) => sum + i.price, 0); // Tautology!
  expect(calculateTotal(items)).toBe(expected);
});

// GOOD: Expected value is a known, independent literal
test("calculateTotal sums line items", () => {
  expect(calculateTotal([{ price: 10 }, { price: 5 }])).toBe(15);
});
```

### D. Minimal Fixtures vs Irrelevant Data Noise

```typescript
// BAD: Giant fake payload full of irrelevant fields obscuring the test's causal factor
test("inactive user cannot place order", async () => {
  const user = {
    id: "u_1",
    name: "Alice",
    email: "alice@example.com",
    avatarUrl: "https://example.com/avatar.png",
    address: { street: "123 Main St", city: "Springfield", zip: "97477" },
    role: "customer",
    preferredLocale: "en-US",
    loyaltyPoints: 120,
    isActive: false, // The only field that actually matters!
  };
  await expect(placeOrder(user, cart)).rejects.toThrow(UserInactiveError);
});

// GOOD: Minimal setup highlighting only the causal condition
test("inactive user cannot place order", async () => {
  const user = createTestUser({ isActive: false }); // Defaults hide noise
  await expect(placeOrder(user, cart)).rejects.toThrow(UserInactiveError);
});
```

### E. Semantic Red vs Structural Red

```typescript
// BAD: Structural/accidental Red (syntax error, broken import, typo)
// Runner output: "TypeError: Cannot read properties of undefined (reading 'split')"
// -> Fails before reaching the domain condition; gives false confidence of sensitivity.

// GOOD: Semantic Red (explicit assertion failure on missing domain behavior)
// Runner output: "Expected [OrderAlreadyPaidError], but received: [OrderResult: success]"
// -> Proves the test is sensitive strictly to the absence of the business invariant.
```

### F. Test Pruning & Consolidation vs Suite Rot

When advancing through vertical slices, earlier low-tier scaffolding tests (Tier 3)
can become redundant once higher-tier invariant or property tests (Tier 1/Tier 2)
exercise the identical boundary through the public seam.

- **Rule:** Keep human-owned Tier 1 invariants forever.
- **Rule:** If an early implementation-detail test is fully subsumed by an invariant
  test, prune or consolidate it during the Refactor phase to keep the test suite lean
  and reduce cognitive debt.

---

## 3. Test Quality & Clean-up Checklist

Evaluate every test against this checklist during the Refactor & Clean-up phase:

- [ ] **Public Seam:** Does the test exercise the system strictly through public interfaces without private access?
- [ ] **Contract Tier:** Does it protect a clear Business Invariant, System Property, or Technical Boundary?
- [ ] **Survival through Refactoring:** Can the internal class structure, file organization, or algorithm be changed without rewriting this test?
- [ ] **Independent Truth:** Does the expected value come from an external fact/literal rather than mirroring code computation?
- [ ] **Minimal Fixtures:** Are only assertion-relevant properties explicitly stated in test setups?
- [ ] **Boundary Mocking:** Are mocks strictly confined to external networks, clocks, or databases?
- [ ] **Semantic Red History:** Did this test physically fail with an explicit assertion mismatch before code was written?
- [ ] **No Weakened Assertions:** Did the test retain its original rigor without relaxed type checks or loosened thresholds?
- [ ] **Test Pruning:** Were redundant or subsumed low-tier scaffolding tests pruned?

