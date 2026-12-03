<div align="center">

# Dengue ML

**Early dengue, from symptoms alone**

A one-page website that explains an open dengue study from Bangladesh and lets anyone try the trained model. The model runs entirely in the browser.

[![Live site](https://img.shields.io/badge/Live_site-Visit_site-0E7C7B?style=for-the-badge&logo=vercel&logoColor=white&labelColor=555555)](https://dengue-ml-website.vercel.app)
[![Code](https://img.shields.io/badge/Model_code-dengue--symptom--ml-181717?style=for-the-badge&logo=github&logoColor=white&labelColor=555555)](https://github.com/Niazul11/dengue-symptom-ml)
[![Dataset](https://img.shields.io/badge/Dataset-Mendeley_Data-9B4F96?style=for-the-badge&logo=mendeley&logoColor=white&labelColor=555555)](https://doi.org/10.17632/t2h5528tc4.1)

![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-ES2020-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.7-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-hosting-000000?style=for-the-badge&logo=vercel&logoColor=white)

![Accessibility](https://img.shields.io/badge/WCAG_2.1-AA-2563A8?style=for-the-badge)
![Dependencies](https://img.shields.io/badge/runtime_dependencies-0-2E7D32?style=for-the-badge)
![Tests](https://img.shields.io/badge/tests-33%2F33_passing-2E7D32?style=for-the-badge&logo=playwright&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-555555?style=for-the-badge)

</div>

---

<p align="center">
  <img src="assets/preview-light.png" alt="Home section in light mode" width="49%">
  <img src="assets/preview-dark.png" alt="Home section in dark mode" width="49%">
</p>
<p align="center">
  <img src="assets/preview-check.png" alt="Five-step dengue check showing an estimate and the answers that moved it" width="80%">
</p>

## About

In its first days, dengue looks like many other fevers, and a lab test is not always close by. This site presents a study in which 1,018 patients tested for dengue at Dhaka Medical College Hospital answered 22 questions about their illness. Five models were trained on these answers to estimate the chance of dengue without a blood test.

The site covers the problem, what the study does differently, the method, the results and the open data, and ends with **Check dengue**, a five-step form that runs the trained neural network.

> **Research tool, not a diagnosis.** The model was trained on one hospital's data and has not been tested on new patients elsewhere.

## Features

| | |
|---|---|
| **In-browser model** | The trained ANN (56 inputs → 32 ReLU units → 1 output) and its preprocessing are embedded in `index.html`. Predictions match scikit-learn to within 1e-9. |
| **Five-step check** | Wizard with a progress bar, per-step validation, Back / Next / Start over, and Enter to continue. |
| **Explained result** | Ring gauge with the estimated chance, plus the four answers that moved the estimate most compared with a typical patient. |
| **Example patients** | Two real held-out responses (one positive, one negative) fill the form in one click. |
| **Bilingual labels** | Every question shows English with a Bangla translation. |
| **Light and dark mode** | Follows the device setting, with a toggle that is remembered. |
| **Navigation** | Floating tab bar that stays on top, with a sliding highlight on the current section and a reading-progress line. |
| **Charts and tables** | Model comparison, confusion matrix, reliability (AUC) bars, SHAP ranking and a 1,018-dot overview, all in plain HTML and SVG. |
| **Accessible** | Keyboard-friendly, screen-reader labels, live result updates and reduced-motion support. Audited with axe-core at five widths in both themes. |
| **Private by design** | No server, no cookies, no analytics. Nothing entered in the form leaves the browser. |

## Tech stack

| Layer | Used |
|---|---|
| Page | HTML5, CSS3 (custom properties, grid, `color-mix`), vanilla JavaScript |
| Fonts | Plus Jakarta Sans, Inter and Hind Siliguri (Google Fonts) |
| Model | Multilayer perceptron trained with scikit-learn 1.7.2, exported to JSON by `tools/export_model.py` |
| Hosting | Vercel (static, with security headers in `vercel.json`) |
| Testing | Playwright (Python) and axe-core |

No build step and no runtime libraries: the whole site is one `index.html` file of about 85 KB.

## How the model runs in the browser

The scikit-learn pipeline is reproduced step by step in JavaScript:

1. **Numeric answers** (age, fever days, temperature, pain ratings, vomiting): missing values are filled with the training median, a missing-temperature flag is added, and each value is standardised.
2. **Categorical answers** (gender, district, area, yes/no questions): one-hot encoded with the training categories. Districts outside the 18 seen in training become all zeros, as in scikit-learn.
3. **Network:** one hidden layer of 32 ReLU units and a logistic output. A result of 50% or more is labelled *Dengue likely*.

## Project structure

```
.
├── index.html                      # the whole site, with the model embedded
├── vercel.json                     # static hosting settings and security headers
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

## Deploy on Vercel

1. Push this repository to GitHub.
2. On [vercel.com](https://vercel.com), choose **Add New → Project** and import the repository.
3. Keep the defaults (no framework, no build command) and press **Deploy**.

Every push to the main branch redeploys the site.

## Tests

```bash
pip install playwright
python -m playwright install chromium
npm install --prefix tests
python tests/test_site.py
```

The script checks that:

- the embedded model matches scikit-learn on 200 reference responses;
- every in-page link works and the tab bar stays on top with the right tab active;
- the five-step check validates input and shows a result, including the example patients, Start over and the theme setting;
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
- Patients already knew their test result when interviewed, so recall may affect some answers.
- The model has not been tested on new patients at other hospitals.

## License

[MIT](LICENSE). The dataset keeps its own CC BY 4.0 license.
