<a href="https://premanshu.netlify.app">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/dragons-still.webp">
    <img src="assets/dragons.webp" alt="Premanshu Kumar: data science, AI/ML, full stack and digital marketing. An ice dragon and a fire dragon fight in a storm." width="100%">
  </picture>
</a>
<img src="assets/numbers.svg" alt="6 projects, each with its weak spot published. 2,545 unseen examples used to test the models. 60 LeetCode problems solved in this repo. 285 contributions in the year to 24 December 2026." width="100%">

<p>
  <a href="https://premanshu.netlify.app"><img src="assets/link-portfolio.svg" alt="Portfolio" height="38"></a>
  <a href="https://www.linkedin.com/in/premanshukumar"><img src="assets/link-linkedin.svg" alt="LinkedIn" height="38"></a>
  <a href="https://leetcode.com/u/premanshuu/"><img src="assets/link-leetcode.svg" alt="LeetCode" height="38"></a>
  <a href="mailto:premanshuu@outlook.com"><img src="assets/link-email.svg" alt="Email" height="38"></a>
</p>

## About me

I'm Premanshu, a computer science student at Lovely Professional University. I work across four fields: data science, AI and machine learning, full stack development and digital marketing.

They fit together. Data shows what is happening, a model suggests what comes next, a web app puts it in someone's hands, and marketing helps the right people find it.

I test my models on data they have never seen, and I say where they fall short. My goal is to work on problems where a good model, or a good product, changes what someone does next.

**I'm open to** internships, data and AI roles, remote work and relocation.

## What I work on

<table>
  <tr>
    <td width="50%" valign="top"><b>Data science</b><br>Cleaning, exploring and modelling data, then explaining what drives the result.<br><sub><a href="https://github.com/Premanshu-Kumar/Airlytics">Airlytics</a></sub></td>
    <td width="50%" valign="top"><b>AI and machine learning</b><br>Deep learning, document search and agents that work within fixed rules.<br><sub><a href="https://github.com/yeshika-02/ASTRA">ASTRA</a>, <a href="https://github.com/Premanshu-Kumar/Oncopath">Oncopath</a>, <a href="https://github.com/Premanshu-Kumar/Arbiter">Arbiter</a>, <a href="https://github.com/Premanshu-Kumar/Cognexa">Cognexa</a></sub></td>
  </tr>
  <tr>
    <td width="50%" valign="top"><b>Full stack</b><br>APIs in Python and interfaces in React and Next.js, so a model becomes something people can use.<br><sub><a href="https://github.com/Premanshu-Kumar/Arbiter">Arbiter</a>, <a href="https://github.com/Premanshu-Kumar/Revenue-Recovery">Revenue-Recovery</a>, <a href="https://github.com/Premanshu-Kumar/Portfolio-Premanshu">Portfolio</a></sub></td>
    <td width="50%" valign="top"><b>Digital marketing</b><br>SEO, social media, ads and content.</td>
  </tr>
</table>

<img src="assets/divider.svg" alt="" width="100%">

## Results, including the bad ones

<img src="assets/results.svg" alt="ASTRA, a team project, sorted 78.2% of 142 unseen stars correctly, but a simple baseline scored 86.6%. Airlytics has an average error of 640 fare units on 2,093 flights, against 1,514 for linear regression. Oncopath caught 114 of 155 cancerous CT slices and missed 41." width="100%">

## Selected projects

### [ASTRA](https://github.com/yeshika-02/ASTRA)

A team research project that sorts variable stars by how their light changes, using NASA TESS data. **I worked on the data and the model.** Built with [Soumyadeb Tripathy](https://github.com/Rexy-5097), [yeshika-02](https://github.com/yeshika-02), Lakshya Agarwal and Arnav Singh.

`Python` `PyTorch` `ONNX` `Next.js` `Three.js`

- **78.2% of 142 unseen stars sorted correctly** across five classes, with a network that combines a CNN and a transformer.
- **It reads each star twice:** once as brightness over time, and once folded over the star's own period.
- **A simple baseline scored 86.6%** on the same stars, which suggests a problem with the labels.
- **Still to do:** re-check the labels and publish the trained weights.

[Read the case study](https://premanshu.netlify.app/work#case-astra)

### [Arbiter](https://github.com/Premanshu-Kumar/Arbiter)

Ask a CSV or Excel file a question in plain English, and see how it got the answer. **[Try it live](https://askarbiter.vercel.app)**

`Python` `LangGraph` `Ollama` `DuckDB` `FastAPI` `React` `TypeScript` `Office.js`

- **Use it where you like:** online, as a website on your PC, inside desktop Excel, or in Streamlit.
- **Deciding is separate from writing.** A small decision engine, or built-in rules, picks SQL or Python, chooses the chart and judges the result. A local AI model writes the code. The online demo uses rules only, with no AI model.
- **It doesn't trust the AI's numbers.** In testing, a summary said 250 people had joined when the table said 27. Now a summary with a number that isn't in the result is replaced by the computed answer.
- **8 of 8 results correct** in a small check with known answers, at about 19 seconds per question, down from about 40.
- **Still to do:** compare the decision engine with a language model, and isolate generated Python more strongly.

[Read the case study](https://premanshu.netlify.app/work#case-arbiter)

### [Revenue-Recovery](https://github.com/Premanshu-Kumar/Revenue-Recovery)

An agent that finds failed payments and overdue invoices, then plans how to follow up. Built for the AI revenue recovery track of a Razorpay challenge.

`Python` `FastAPI` `scikit-learn` `React` `Docker`

- **The agent never has the last word.** Fixed rules can allow an action, block it or send it to a person, and every decision goes into an audit log.
- **Clear limits:** it can act alone up to ₹10,000, a person must approve anything above ₹50,000, and it stops after three retries or messages.
- **Follow-ups in three languages:** English, Hindi and Hinglish.
- **Still to do:** test it on real payment history. Payments are simulated for now, so its totals aren't real money recovered.

[Read the case study](https://premanshu.netlify.app/work#case-revenue-recovery)

### [Oncopath](https://github.com/Premanshu-Kumar/Oncopath)

Looks for pancreatic cancer in CT slices, with heatmaps that show where the network was looking.

`Python` `TensorFlow` `FastAPI` `Next.js` `Docker`

- **239 of 310 test slices correct (77.1%),** with a ResNet50 model trained in two phases and an area under the ROC curve of 0.889.
- **It missed 41 of 155 cancerous slices.** That is far too many for clinical use, so this is a learning project, not a diagnostic tool.
- **Image loading is 3.19 times faster** after I rebuilt it, from 93.8 to 299.1 images per second.
- **Still to do:** remove 70 duplicate files, some shared between the test and validation sets, and score it again.

[Read the case study](https://premanshu.netlify.app/work#case-oncopath) or [open the project page](https://premanshu-kumar.github.io/Oncopath/)

### [Airlytics](https://github.com/Premanshu-Kumar/Airlytics)

Estimates what a flight should cost from its route, airline, timing and stops, then explains what drove the price.

`Python` `scikit-learn` `XGBoost` `SHAP` `FastAPI` `Next.js`

- **R² of 0.902 on 2,093 unseen flights,** the best of five models I compared.
- **Average error of 640 fare units,** against 1,514 for linear regression.
- **Every estimate is explained** with SHAP. Flight duration mattered most, followed by airline.
- **Still to do:** improve the rare, expensive tickets, where the errors are largest.

[Read the case study](https://premanshu.netlify.app/work#case-airlytics)

## More projects

| Project | What it does | Built with |
|---|---|---|
| **[Cognexa](https://github.com/Premanshu-Kumar/Cognexa)**<br>[Case study](https://premanshu.netlify.app/work#case-cognexa) | Answers questions from your own documents, checks each answer against them and highlights the sentence it came from. 19 of 20 AI answers were right when checked by hand | Flask, React, ChromaDB, SQLite, Docker |

**What still needs work**

- **Cognexa:** only 20 AI answers have been checked so far. A test of all 153 questions is under way.

<img src="assets/divider.svg" alt="" width="100%">

## Tools

<img src="assets/tools.svg" alt="Data: Python, Pandas, NumPy, DuckDB, Matplotlib, Plotly. AI and ML: scikit-learn, PyTorch, TensorFlow, ONNX, LangChain, LangGraph. Full stack: TypeScript, React, Next.js, FastAPI, Flask, Docker." width="100%">

I also use SQL, C++, Java, Power BI and Excel. Right now I'm strengthening my statistics, data structures and algorithms, and database management.

## LeetCode

The numbered folders in this repository are my LeetCode solutions, mostly in Python and SQL. They sync automatically as I solve problems.

<a href="https://leetcode.com/u/premanshuu/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://leetcard.jacoblin.cool/premanshuu?theme=dark&ext=heatmap&animation=false">
    <img src="https://leetcard.jacoblin.cool/premanshuu?theme=light&ext=heatmap&animation=false" alt="LeetCode progress for premanshuu">
  </picture>
</a>
