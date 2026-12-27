```mermaid
flowchart TD
A[input hours] --> B(hours <=2)
B[hours <=2] --> C(fee=0)
C[fee=0] --> D(formula)
D[Formula: DAILY_CAP = 5 * 5]
```