# Master Roadmap: Math → ML → Deep Learning → Generative AI → Agentic AI → Production

**153 units** across 15 stages. A unit takes 1-3 days. At 3-4 focused hours a day, 6 days a week:

- **Core (through Capstones, D100): about 8.5 months**
- **Everything (including Advanced AI and Career prep): about 11 months**
- **Start applying for jobs: around month 6-7**, after Phase 7, while you keep learning.

## How every unit works

1. **Socratic session** in chat: diagnostic, questions, derivations. Theory and maths are earned, not skimmed.
2. **Derive it by hand**: the key equation on paper (loss, gradient, update rule).
3. **Build it from scratch** (NumPy first), then with the library (scikit-learn / PyTorch).
4. **Flagship project**: a hard, interesting problem, typed by hand.
5. **Note + commit**: what you learned, what broke, pushed to GitHub.
6. **Next morning**: rewrite yesterday's core code from memory.

Level targets (Socratic skill map, 0-5): reach **4/5** on every subskill before leaving a phase. **5/5** on the topics your capstones depend on.

---

## Phase 0: Prerequisites (~5.5 wk)
**Tools:** NumPy, Pandas, visualization, SQL basics and advanced.
**Math (deep):**
- **M1 Linear algebra I:** vector spaces, dot product, norms, matrix multiplication as transformation, rank, inverse, linear systems, orthogonality, projections.
- **M2 Linear algebra II:** eigenvalues and eigenvectors, diagonalization, SVD, positive definite matrices.
- **M3 Calculus:** derivatives, chain rule, Taylor series, exp/log behaviour.
- **M4 Multivariable calculus:** gradients, Jacobians, Hessians, matrix calculus.
- **M5 Probability:** axioms, random variables, joint/marginal/conditional, Bayes, expectation, variance, key distributions, law of large numbers, CLT.
- **M6 Statistics:** estimators, bias and variance, MLE, MAP, confidence intervals.
- **M7 Optimization:** convexity, gradient descent convergence, SGD, momentum, Adam, Lagrange multipliers, KKT.
- **M8 Information theory:** entropy, cross-entropy, KL divergence, mutual information.

## Phase 1: Data Science Foundations (D01-D07, ~2 wk)
Linear regression (OLS derived from scratch), statistics, probability, data cleaning, EDA, feature engineering, mini capstone.
**Theory:** normal equation, Gauss-Markov, residual diagnostics, leakage.

## Phase 2: Core Machine Learning (D08-D30, ~6.5 wk)
Multiple and polynomial regression, gradient descent, regularization, logistic regression, KNN, trees, random forest, SVM, Naive Bayes, ensembles, boosting, XGBoost, LightGBM, CatBoost, imbalanced data, evaluation, cross-validation, tuning, feature selection, explainability (SHAP), anomaly detection, clustering, PCA.
**Theory:** bias-variance decomposition, MLE view of logistic regression, entropy and Gini, SVM duality and kernels, boosting as gradient descent in function space, PCA via SVD.

## Phase 3: Serious Machine Learning (D31-D40, ~2.5 wk)
Recommenders, segmentation, churn, credit risk, fraud, forecasting, demand, pricing, predictive maintenance, financial ML, time series, ML pipelines, capstone day.

## Phase 4: Deep Learning (D41-D50, ~4 wk)
Neural networks, **backpropagation implemented by hand**, PyTorch, training dynamics, regularization, MNIST, Fashion-MNIST, CNNs, transfer learning.
**Theory:** universal approximation, backprop as the chain rule on a graph, initialization (Xavier/He), vanishing and exploding gradients, batch norm, optimizer behaviour, convolution as a linear operator.

## Phase 5: Computer Vision (D51-D56, ~2 wk)
OpenCV, classification, augmentation, detection and YOLO, segmentation, embeddings and visual search, OCR.

## Phase 6: NLP (D57-D67, ~3 wk)
Preprocessing, BoW, TF-IDF, text classification, word embeddings, Word2Vec, RNNs, LSTM, GRU, attention, transformers.
**Theory:** softmax and cross-entropy, BPTT, why LSTM gates fix gradient flow, scaled dot-product attention derived, positional encoding.

## Phase 7: Generative AI and LLMs (D68-D73, ~2 wk)
LLM APIs, tokenization, prompting, structured outputs, temperature and sampling, context windows, embeddings, function calling, LLM applications, Hugging Face, fine-tuning vs RAG vs prompting.

## Phase 8: RAG (D74-D82, ~2 wk)
Basic RAG, ingestion, chunking, vector databases, semantic and hybrid search, reranking, evaluation, multimodal RAG.

## Phase 9: Agentic AI (D83-D89, ~2 wk)
Tool-calling agents, planning, memory, LangGraph, multi-agent systems, agent evaluation, production agents, guardrails and failure modes.

## Phase 10: MCP (D90, ~0.5 wk)
Fundamentals, servers, clients, tools, resources, database access, a custom MCP system.

## Phase 11: Production / MLOps (D91-D98, ~2 wk)
FastAPI, Docker, MLflow, model registry, CI/CD, AWS, monitoring, production pipelines.

## Capstones (D99-D100, ~2 wk)
Large engineering days: PortfolioOS, FootballIQ, Data Pipeline Incident Commander. Treated as serious systems, not daily projects.

## Phase 12: Advanced AI and Engineering (D101-D125, ~8 wk)
- **Stats and causality:** A/B testing, Bayesian methods, causal inference.
- **Reinforcement learning:** MDPs, Q-learning, DQN, policy gradients, PPO.
- **Generative models:** autoencoders, VAEs, GANs, diffusion.
- **Other architectures:** graph neural networks, audio and speech, deep learning for time series.
- **LLM depth:** GPT from scratch, LoRA/QLoRA, RLHF and DPO, quantization and distillation, inference serving, vision transformers and CLIP.
- **Data engineering:** Spark, Airflow, dbt, Kubernetes, DVC, feature stores.
- **Professional skills:** responsible AI and safety, ML system design, reproducing a research paper, a Kaggle competition.

## Career and Portfolio (D126-D140, ~3 wk)
Interview drills (theory, coding, SQL, system design), resume and LinkedIn, portfolio polish, GitHub profile, blog posts, mock interviews, applications.

---

## Optional deep dives (`extras/`)
Survival analysis, Gaussian processes, classic NLP tasks (NER, parsing), advanced optimization, LLM evaluation and red-teaming, computer-use agents.

## Honest caveats
- "Everything in AI" has no finish line. This plan covers every major area with real depth.
- The timeline assumes near-daily work. If you slip a week, the dates slip; the order does not change.
- Understanding gates progress, not the calendar.
