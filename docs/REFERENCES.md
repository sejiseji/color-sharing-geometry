# References and scope

These are representative antecedents examined during preparation. The literature search was limited and does not establish priority, novelty or patentability.

- OpenAI, [Arithmetic tensor geometry](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026), 2026-12-11. Placed shared-label tensor constructions and their geometric costs under the paper's hypotheses.
- OpenAI, [Simultaneous adelic comparison and arithmetic tensor geometry](https://github.com/openai/math/tree/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026), 2026-12-14. Shared-label formula and arithmetic comparisons.
- Bryant and Tupper, [Diversities and the Geometry of Hypergraphs](https://arxiv.org/abs/1312.5408), 2014. Multisite geometric costs are existing mathematics.
- Robeva and Seigal, [Duality of Graphical Models and Tensor Networks](https://arxiv.org/abs/1710.01437), 2017. Factor-based and tensor-network representations are established.
- Land and McCann, [Lightness and Retinex Theory](https://doi.org/10.1364/JOSA.61.000001), 1971; Fairchild and Johnson, [Meet iCAM](https://www.cis.rit.edu/people/faculty/johnson/pub/icam_cic10.pdf), 2002. Spatially dependent appearance is not new.
- Ottosson, [A perceptual color space for image processing](https://bottosson.github.io/posts/oklab/), 2020. Source of the Oklab conversion coefficients used in the initial synthetic example.
- Tan et al., [Efficient palette-based decomposition and recoloring of images via RGBXY-space geometry](https://cragl.cs.gmu.edu/fastlayers/), 2018. Geometric palette methods are established.
- [LoCoPalettes: Local Control for Palette-based Image Editing](https://cragl.cs.gmu.edu/locopalettes/), 2023. Local palette influence and hierarchical propagation are established.
- [Color-mapped noise vector fields for generating procedural micro-patterns](https://doi.org/10.1111/cgf.14693). Shared stochastic state and color maps are established; a conventional LUT exactly reproduces the simple shared-color examples.

The research question is the specific combination of material-specific finite-state color maps and an explicit ATG-inspired geometric cost for their declared shared states. Neither general tensor factorization nor the usual modular linear algebra employed here is claimed as new. The papers are referenced, not redistributed.

## Additional close antecedents identified in review

- Gray & Wyner, [Source Coding for a Simple Network](https://doi.org/10.1002/j.1538-7305.1974.tb02812.x), 1974; Viswanatha, Akyol & Rose, [The Lossy Common Information of Correlated Sources](https://arxiv.org/abs/1403.8093), 2014. Common/private channels and individual distortion constraints precede the partial-synchronization proposal; the rate region is not the declared mean-width cost here.
- Viswanatha, Akyol & Rose, [Minimum Communication Cost for Joint Distributed Source Coding and Dispersive Information Routing](https://arxiv.org/abs/1209.4383), 2012. Spatial/network-aware distribution of only the necessary parts of shared information is established. Do not equate our support-width price with actual minimum communication cost in that network model.
- Ramakrishnan, Rose & Gersho, [Constrained-Storage Vector Quantization with a Universal Codebook](https://scl.ece.ucsb.edu/sites/default/files/publications/d98_2_0.pdf), 1998. Shared codebooks for multiple sources and storage/distortion trade-offs are existing techniques.
- Orchard & Bouman, [Color Quantization of Images](https://charlesbouman.org/publications/orig-pdf/sp1.pdf), 1991; Puzicha et al., [On Spatial Quantization of Color Images](https://doi.org/10.1109/83.841942), 2000. Palette selection, quantization and spatial/contextual constraints are established. We did not benchmark these full image algorithms; the one-factor benchmark uses a matched minimax representative codebook and fixed-site prepass.
- Zhang & Wandell, [A Spatial Extension of CIELAB for Digital Color Image Reproduction](https://www.cns.nyu.edu/csh/csh04/Articles/Zhang-Wandell-96.pdf), 1996; Bujack et al., [The non-Riemannian nature of perceptual color space](https://pmc.ncbi.nlm.nih.gov/articles/PMC9170152/), 2022. Color-distance and spatial-perception models must not be equated with the chosen metric's mathematical error bound. The present ΔE76 thresholds are experimental constraints, not universally applicable human perceptibility thresholds.

**Comparison boundary.** The current contribution is an explicit finite color-response representation with declared placed factor costs and the derived restricted statements. The listed works overlap the ingredients strongly. Empirical superiority, scientific priority, or a new color space have not been established, and a limited literature review cannot exclude equivalent prior formulations.
- Choquet, [Theory of capacities](https://numdam.org/articles/10.5802/aif.53/), 1954; Faigle & Grabisch, [A Discrete Choquet Integral for Ordered Systems](https://arxiv.org/abs/1102.1340), 2011. The threshold response-width integral is an instance of a finite Choquet integral, not a new integration operation.
