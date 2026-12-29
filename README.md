<div align="center">

# Dengue ML

**An open study of 1,018 patients tested for dengue in Bangladesh**

A one-page website that explains the study and shows how the trained model responds to a set of answers. The model runs entirely in the browser.

[![Live site](https://img.shields.io/badge/Live_site-Visit_site-0E7C7B?style=for-the-badge&logo=cloudflare&logoColor=white&labelColor=555555)](https://dengue-ml.pages.dev)
[![Code](https://img.shields.io/badge/Model_code-dengue--symptom--ml-181717?style=for-the-badge&logo=github&logoColor=white&labelColor=555555)](https://github.com/Niazul11/dengue-symptom-ml)
[![Dataset](https://img.shields.io/badge/Dataset-Mendeley_Data-9B4F96?style=for-the-badge&logo=mendeley&logoColor=white&labelColor=555555)](https://doi.org/10.17632/t2h5528tc4.1)

![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-ES2020-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.7-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Cloudflare Pages](https://img.shields.io/badge/Cloudflare_Pages-hosting-F38020?style=for-the-badge&logo=cloudflarepages&logoColor=white)

![Accessibility](https://img.shields.io/badge/WCAG_2.1-AA-2563A8?style=for-the-badge)
![Dependencies](https://img.shields.io/badge/runtime_dependencies-0-2E7D32?style=for-the-badge)
[![Tests](https://img.shields.io/github/actions/workflow/status/Niazul11/dengue-ml-website/ci.yml?branch=main&style=for-the-badge&label=36%20tests)](https://github.com/Niazul11/dengue-ml-website/actions/workflows/ci.yml)
![License](https://img.shields.io/badge/license-MIT-555555?style=for-the-badge)

</div>

---

<p align="center">
  <img src="assets/preview-light.png" alt="Dot chart of 1,018 patients by highest temperature, light mode" width="49%">
  <img src="assets/preview-dark.png" alt="The same dot chart in dark mode" width="49%">
</p>
<p align="center">
  <img src="assets/preview-check.png" alt="Five-step model demo showing the model score and the answers that moved it" width="80%">
</p>

## About

In its first days, dengue looks like many other fevers. This site presents a study in which 1,018 patients tested for dengue at Dhaka Medical College Hospital (630 positive ward inpatients and 388 negative outpatients) answered 22 questions about their illness. All of them were interviewed after their test result was known. Five models were trained to separate the two groups from these answers alone, so the scores do not show accuracy before a test.

The site opens with a short summary and a dot chart where every dot is one patient. It then covers the background, earlier studies, the method, the results and the open data, and ends with a **Model demo**, a five-step form that runs the trained neural network.

> **Research demo, not a diagnosis.** The demo cannot tell anyone whether they have dengue. The model learned from patients at one hospital who already knew their result, and it has not been tested on new patients.

## Features

| | |
|---|---|
| **In-browser model** | The trained ANN (56 inputs → 32 ReLU units → 1 output) and its preprocessing are embedded in `index.html`. Predictions match scikit-learn to within 1e-9. |
| **Five-step demo** | Wizard with a progress bar, per-step validation, Back / Next / Start over, and Enter to continue. |
| **Explained result** | A scale with a model score from 0 to 100, plus the four answers that moved it most compared with a typical patient. The score is not shown as a probability because the ANN is overconfident. |
| **Examples** | Two anonymous held-out records from the open dataset (one positive, one negative) fill the form in one click. |
| **Bilingual labels** | Every question shows English with a Bangla translation. |
| **Light and dark mode** | Follows the device setting, with a toggle that is remembered. |
| **Navigation** | Menu bar that stays on top and marks the current section. |
| **Patient dots** | 1,018 dots, one per patient, regroup by temperature, headache, muscle pain, appetite or fatigue. The same numbers are available as a table. |
| **Charts and tables** | Model comparison, the 198 test patients as dots, AUC bars and SHAP ranking, without a chart library. |
| **Accessible** | Keyboard-friendly, screen-reader labels, live result updates and reduced-motion support. Audited with axe-core at five widths in both themes. |
| **Private by design** | No server, no cookies, no analytics. Nothing entered in the form leaves the browser. |

## Tech stack

| Layer | Used |
|---|---|
| Page | HTML5, CSS3 (custom properties, grid), canvas, vanilla JavaScript |
| Fonts | Schibsted Grotesk and Hind Siliguri, served from `fonts/` (SIL Open Font License) |
| Model | Multilayer perceptron trained with scikit-learn 1.7.2, exported to JSON by `tools/export_model.py` |
| Hosting | Cloudflare Pages (static, with security headers in `_headers`) |
| Testing | Playwright (Python) and axe-core |

No build step and no runtime libraries: the whole site is one `index.html` file of about 90 KB plus its fonts.

## How the model runs in the browser

The scikit-learn pipeline is reproduced step by step in JavaScript:

1. **Numeric answers** (age, fever days, temperature, pain ratings, vomiting): missing values are filled with the training median, a missing-temperature flag is added, and each value is standardised.
2. **Categorical answers** (gender, district, area, yes/no questions): one-hot encoded with the training categories. Districts outside the 18 seen in training become all zeros, as in scikit-learn.
3. **Network:** one hidden layer of 32 ReLU units and a logistic output. A score of 50 or more is labelled *Closer to the positive group*.

## Project structure

```
.
├── index.html                      # the whole site, with the model embedded
├── fonts/                          # the two fonts and their licenses
├── _headers                        # security headers on Cloudflare Pages
├── vercel.json                     # the same headers on Vercel
├── assets/                         # screenshots used in this README
├── tools/
│   └── export_model.py             # re-embeds a trained ANN into index.html
└── tests/
    ├── test_site.py                # end-to-end and accessibility checks
    ├── reference_predictions.json  # scikit-learn outputs for 200 responses
    └── package.json                # axe-core for the accessibility audit
```

## Run locally

Open `index.html` in a browser. Nothing else is needed.

To serve it over HTTP instead:

```bash
python -m http.server 8000
# then open http://localhost:8000
```

## Deploy

Upload `index.html`, `_headers` and `fonts/` to a Cloudflare Pages project. There is no build command.

## Tests

```bash
pip install playwright
python -m playwright install chromium
npm install --prefix tests
python tests/test_site.py
```

The script checks that:

- the embedded model matches scikit-learn on 200 reference responses;
- the dots add up to 630 positive and 388 negative patients;
- every in-page link works and the menu stays on top with the right section marked;
- the five-step demo validates input and shows a result, including the two examples, Start over and the theme setting;
- there is no sideways scrolling and no axe-core violation (WCAG 2.1 AA and best practice) at 1440, 1024, 768, 390 and 360 px in light and dark mode.

## Updating the model

After retraining with the model code, run:

```bash
python tools/export_model.py path/to/models/ann.joblib
```

This rewrites the `MODEL` line in `index.html`. Run the tests again afterwards. They compare against the saved reference predictions, so those need regenerating if the model changes.

## Data and code

- **Dataset:** [doi.org/10.17632/t2h5528tc4.1](https://doi.org/10.17632/t2h5528tc4.1), Mendeley Data, CC BY 4.0
- **Model training and evaluation:** [github.com/Niazul11/dengue-symptom-ml](https://github.com/Niazul11/dengue-symptom-ml), MIT License

## Limitations

- Data come from one hospital and one season; most patients were male and from urban areas.
- All patients already knew their test result when interviewed, so recall may have shaped their answers.
- Positive patients were ward inpatients and negative patients were outpatients, so part of the difference may reflect severity and care setting.
- Outpatients reported their own test results, and the type of test was not recorded.
- The ANN probabilities are too extreme and would need recalibration before any use.
- The model has not been tested on new patients at other hospitals.

## License

[MIT](LICENSE). The dataset keeps its own CC BY 4.0 license.
