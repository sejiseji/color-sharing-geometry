# 5. Laws of color-response compatibility (v0.1-FL)
[Japanese manuscript](LAWS.ja.md). A binary relation R on regional color-response signatures describes compatible pairs. Composition (R;S)(a,c) means there exists the same intermediate response b with R(a,b) and S(b,c). This expresses compatibility, not causality or recovery of an arbitrary three-way joint law.

Composition is associative, has the diagonal as identity, distributes over union on either side, and reverses order under converse. It is not generally commutative, and intersection distributes only as an inclusion in general. Projection preserves union but not intersection. The counterexamples use binary response labels and distinguish different intermediate witnesses. Lost information does not generally have an inverse operation.

A support relation does not record multiplicities or geometry. Counting independent matches by intermediate response uses ordinary matrix multiplication, not an arbitrary correlated joint distribution. Removing an observed intermediate response does not automatically remove generation cost. This separation is essential.

Laws.lean gives general logical proofs; verify_laws.py enumerates all 4,096 triples of binary relations. The relational laws are known mathematics ([Tarski 1941](https://www.cl.cam.ac.uk/teaching/1213/Databases/Tarski_1941.pdf), [Codd 1970](https://sfu-db.github.io/dbsystems/Papers/p377-codd.pdf)); we do not claim a new algebraic ring or field.

Review clarification: multiplying count matrices is not multiplying joint probability tables. Given consistent P_AB and P_BC and conditional independence of A and C given B, P_AC(a,c)=sum over b with P_B(b)>0 of P_AB(a,b)P_BC(b,c)/P_B(b). Without this assumption the two marginals do not determine the joint law.
