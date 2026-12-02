<a href="https://harigovind777.github.io"><img src="assets/header.svg" width="100%" alt="Harigovind R. Web developer and machine learning, Trivandrum, Kerala; B.Tech AI &amp; ML, class of 2027. An ID badge swings on a red lanyard beside the name."></a>

I build web systems, and models I try hard to break before anyone else gets the chance. B.Tech in AI &amp; ML at Chinmaya Vishwa Vidyapeeth, class of 2027, based in Trivandrum, Kerala. Open to internships in web development and applied machine learning.

**[Portfolio](https://harigovind777.github.io)** &nbsp;·&nbsp; **[LinkedIn](https://www.linkedin.com/in/hari-govind-436230294/)** &nbsp;·&nbsp; **[Email](mailto:hmk94302@gmail.com)**

## Bone scaffold lab

*Thesis · prediction and inverse design*

Predicts how 3D-printed biopolymer bone scaffolds behave, both how strong they are and how they break down in the body, then runs the model backwards to propose a scaffold worth printing. No public dataset covered both, so I built one: my own finite-element simulations, fused with measurements collected from published papers.

| **1,864** | **18** | **63** | **R² 0.829** |
|:--|:--|:--|:--|
| simulated specimens | scaffold architectures | measured results from 12 papers | fusing cheap simulations with only four high-fidelity runs (0.269 without them) |

The finding I trust most is a correction. Random cross-validation scored the simulations at R² 0.977; holding out whole architectures dropped it to 0.548. On published printability data, random splits claimed 0.747 accuracy, but grouped by publication it fell to 0.593, against a 0.555 majority-class baseline. The project reports the grouped numbers.

`Python` `NumPy` `SciPy` `scikit-learn` `Voxel FEM` `Co-kriging` `WebGL`

Private: it's my thesis. Happy to walk through the code and the results.

## Other work

| Project | What it is | Built with |
|:--|:--|:--|
| [**WildID**](https://github.com/Sym-jay/WildID) | Team project with the Zoological Survey of India. Identifies CITES-protected marine species from a photo with three PyTorch classifiers, and falls back to an on-device model when the network drops. | Flutter, PyTorch, Flask |
| [**Pictalog**](https://github.com/Harigovind777/pictalog) | In progress. Turns any product list (a spreadsheet, a PDF, a photo of a printed price list) into a shareable catalog with a realistic photo of every product, made by a local image model. | FastAPI, React, TypeScript, Ollama |
| [**GlassLock**](https://github.com/Harigovind777/glasslock) | Locks a Mac from an iPhone without stopping what's running: the screen turns to frosted glass until Touch ID or the password. | Swift, macOS, Shortcuts |
| [**Agent-ready task API**](https://github.com/Harigovind777/Agent-Api-Task) | An Express task API that AI agents can drive as well as people: a manifest for tool discovery and an instruction endpoint, alongside REST, filtering, comments and stats. | Node.js, Express |
| [**Medlab Enterprises**](https://github.com/Harigovind777/medlab-site) | Shipped during my internship: the distributor website for the AOSYS line, without a framework, so it stays fast on the phones its customers use. | HTML, CSS, JavaScript |
| **Panchayath voter lookup** | Fast search over residents and booth-level voter counts for Pallichal Panchayat, on real administrative data. Private. | TypeScript, Next.js |
| **AI resume analyzer** | Reads a CV in the browser and returns a score and concrete suggestions for a job, with no backend. | JavaScript, HTML, CSS |
| **ZSI field app** | Structured field data collection for the Zoological Survey of India's zoology department. Private. | Flutter, Dart |

## The stack

<img src="assets/stack.svg" width="100%" alt="Skills, sized by how many of the projects above use them. Most used: HTML/CSS, JavaScript and Python, four each.">

Bigger names are used in more of the work above. Also: finite element methods, Gaussian processes, multi-fidelity fusion, leakage-aware validation, REST API design.

## Reach me

**[Portfolio](https://harigovind777.github.io)** &nbsp;·&nbsp; **[LinkedIn](https://www.linkedin.com/in/hari-govind-436230294/)** &nbsp;·&nbsp; **[Email](mailto:hmk94302@gmail.com)**

Open to internships in web development and applied machine learning.
