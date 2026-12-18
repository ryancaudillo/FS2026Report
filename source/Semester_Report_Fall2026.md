# Fall 2026 Semester Report

**Author:** Ryan Caudillo (M.S. Computer Engineering; advisor Dr. Mohamed Nafea, co-advisor Dr. Sahra Sedigh Sarvestani)
**Project Titles:** (1) Shapley-Guided Attribution-Augmented Attention (Shap AAA); (2) Self-Supervised Learning Hierarchical Attention Network for EKGs (SSL-HAN)
**Date:** December 17, 2026

## Project Objectives

Both projects are about explainable machine learning: making a model's explanation match how it actually made its decision.

**Shap AAA** (lab project with Dr. Nafea, with Chris, guided by Yev Vainerman)
- An AI language model reads a census record and gives a risk score: the chance the person earns over $50,000. What it pays attention to may not match what actually drives that score.
- Goal: test whether Shapley values (how much each fact moves the result) can steer that attention so the score stays accurate and is fairer across groups (people with the same true outcome should get similar scores, whatever their race or sex). The end deliverable is a publication.

[FIG shapaaa]

**SSL-HAN: Self-Supervised Learning Hierarchical Attention Network for EKGs** (explainable AI (XAI) project with Yev Vainerman and Adam Koniecko)
- Goal: a model that diagnoses heart conditions from 12-lead EKGs using very few cardiologist labels, by first learning from about 800,000 unlabeled EKGs.
- Our lab's model (HAN) reads the EKG beat by beat, so each diagnosis can be traced back to single heartbeats.
- Test: with 1%, 10% or 100% of the labels, does pretraining improve diagnosis?

[FIG sslhan]

## Timeline

[GANTT]

## Major Accomplishments

Code is in the SHAP-AAA-LLM (https://github.com/ryancaudillo/SHAP-AAA-LLM) and SSL-HAN (https://github.com/ryancaudillo/SSL-HAN) repositories. Documents and editable figure sources are in the FS2026Report repository (https://github.com/ryancaudillo/FS2026Report). The repositories are private; I can add read access on request.

**Shap AAA**

| Date | Accomplishment | Documentation |
| --- | --- | --- |
| 11/6 | Reproduced the folktexts benchmark on Gemma 2B within 0.02 AUC of the paper; tested 16 small models | [SHAP-AAA-LLM](https://github.com/ryancaudillo/SHAP-AAA-LLM); [docs/Weekly_Report_11-2_to_11-8.pdf](https://github.com/ryancaudillo/FS2026Report/blob/main/docs/Weekly_Report_11-2_to_11-8.pdf) |
| 11/16 to 11/20 | Built an attention probe that reads and edits attention, matching standard attention on 5 models; mapped each census sentence to its tokens | [SHAP-AAA-LLM: attention_probe.py](https://github.com/ryancaudillo/SHAP-AAA-LLM/blob/main/src/attention/attention_probe.py), [gather.py](https://github.com/ryancaudillo/SHAP-AAA-LLM/blob/main/src/attention/gather.py) |
| 11/19 | Found census facts are about half the prompt but get only 5 to 7% of the attention (Gemma 2B) | [docs/Ryan_Final_Presentation_12-10.pptx](https://github.com/ryancaudillo/FS2026Report/blob/main/docs/Ryan_Final_Presentation_12-10.pptx) |
| 12/7 | Literature review of 9 attention papers, with a deck and reading list for Yev | [docs/lit_review_AAA_ryan.pdf](https://github.com/ryancaudillo/FS2026Report/blob/main/docs/lit_review_AAA_ryan.pdf) |
| 12/11 to 12/13 | First graded-scaling runs on Qwen2-1.5B and Gemma-2B (local). On Qwen the gap between groups dropped 38% with no significant accuracy cost; on Gemma it did not improve | [docs/Graded_Scaling_Results_12-13.html](https://github.com/ryancaudillo/FS2026Report/blob/main/docs/Graded_Scaling_Results_12-13.html), [docs/SHAP-AAA_Pipeline_12-13.html](https://github.com/ryancaudillo/FS2026Report/blob/main/docs/SHAP-AAA_Pipeline_12-13.html), [docs/SHAP-AAA_Hurdles_12-13.html](https://github.com/ryancaudillo/FS2026Report/blob/main/docs/SHAP-AAA_Hurdles_12-13.html) |

**SSL-HAN**

| Date | Accomplishment | Documentation |
| --- | --- | --- |
| 10/30 | Compared contrastive self-supervised methods; project proposal with the team | [docs/XAI_Project_Proposal.pdf](https://github.com/ryancaudillo/FS2026Report/blob/main/docs/XAI_Project_Proposal.pdf) |
| 11/9 to 11/15 | Trained the HAN on MIMIC-IV-ECG and built the masked-beat model | [SSL-HAN](https://github.com/ryancaudillo/SSL-HAN) |
| 11/16 to 12/6 | Pretraining script and 12 automated checks; first runs. Pretraining beat an untrained model at every label amount, most at 1% of labels (+4.6 AUC points) | [docs/XAI_Ryan_Individual_Report.pdf](https://github.com/ryancaudillo/FS2026Report/blob/main/docs/XAI_Ryan_Individual_Report.pdf) |
| 12/8 | My individual progress report; Yev compiled the team mid-progress report from ours | [docs/Mid_Progress_Report_XAI.pdf](https://github.com/ryancaudillo/FS2026Report/blob/main/docs/Mid_Progress_Report_XAI.pdf) |

**Other**
- Outreach: Miner Champions high school visit (11/24) and a Teen Science Café talk at the Kaleidoscope Discovery Center (12/3), "Right for the Wrong Reason: How AI Thinks."

## Challenges Encountered

**Resolved**
- The Shap AAA idea already exists (Dr. Nafea, 12/9). We reframed it: our contribution is how carefully and completely we run the study.
- Measuring attention changed the result: 16-bit math moved outputs about 2%, and folktexts reused old scores. I now run edits in 32-bit and tag every run.
- An untrained EKG model already scores well (73.9 AUC at 1% of labels), so I report the gain over it, not only scores against other papers.

**Open**
- Exact Shapley values need 1,024 model runs per record. Idea: compare exact and sampled values on about 10 rows to see how many samples are enough.
- When a model shows almost no gap between groups (Gemma), the fairness push has no clear direction, and two fairness rules pull against each other. Idea: test on models that do show a gap first, like Qwen, and run larger tests with more samples, other methods and more experiments.

## Next Steps

- SSL-HAN: full pretraining on the Hellbender cluster, the probe runs and per-beat scores, and the final report (Fri 12/18).
- Shap AAA: read Dr. Nafea's close works, test Shapley approximations, and build the training-time version to compare against graded scaling.
- Validation: compare Shap AAA against existing methods (PASTA, TaSc, Mehrabi et al.) and SSL-HAN against an untrained model and published results; show each on small models first, then at full scale.
- Move larger models to the cluster.
- Catch up on the CS229 ML notes over break.
- Wish list: find the smallest share of labels that is enough for SSL-HAN (Dr. Sedigh's question).

**Planned publications**

| Subject | Venue | Target date |
| --- | --- | --- |
| Shap AAA: Shapley-guided attention for fair LLM risk scores | TBD | TBD |

**Waiting on**
- Dr. Nafea: which spring courses to take from the list I sent on 11/30.
- Yev and Dr. Nafea: which fairness rule the study targets.

## Conclusions

**What did you learn?**
- To check results before building on them. In Shap AAA, I reproduced the folktexts benchmark first and wrote checks with known answers.
- To search for existing work before building. In Shap AAA, close versions of our idea already existed.
- I work best on a team when I keep the others updated on where I am.

**Most enjoyable aspect:** The Teen Science Café talk at the Kaleidoscope Discovery Center (12/3). It was really fun.

## Self-assessment

- **Overall score:** 7/10. I learned a lot this semester, most of all about myself: how I work best, and what I need to keep working on to keep improving semester over semester.
- **What did you do well?** I consistently checked my results before adding another layer on top of them, adding checks throughout the process: I reproduced the folktexts benchmark within 0.02 AUC of the paper and wrote 12 automated checks for my pretraining code. I also started keeping a research journal, which has been very helpful for keeping track of my work, and sent weekly progress reports to Dr. Nafea and Dr. Sedigh since mid-October.
- **What will you do differently?** Talk more in meetings, spend more time preparing for presentations, take more notes, and notice earlier when I'm overextended.

## End-of-Semester Check List

- [x] I have sent up-to-date contact information (email and a mobile number) to Dr. Sedigh Sarvestani, so she can contact me if any of my research files are missing or corrupt.
  - ryancaudillo@outlook.com, rbc2tc@umsystem.edu, 6363878584
- [x] I have documented all code I wrote during the past semester. This code can be found in the SHAP-AAA-LLM (https://github.com/ryancaudillo/SHAP-AAA-LLM/blob/main/README.md) and SSL-HAN (https://github.com/ryancaudillo/SSL-HAN/blob/main/README.md) repositories on GitHub. Give a very specific link so your documentation can be checked.
- [x] I have uploaded editable source files of any figures I created for the project this semester. Related files can be found in the FS2026Report repository on GitHub (https://github.com/ryancaudillo/FS2026Report/tree/main/figures). If you don't have figures, explain why.
- [x] I have updated my "research objectives and accomplishments" file.
  - Research_Objectives_and_Accomplishments_Ryan_Caudillo.docx, in https://github.com/ryancaudillo/FS2026Report
- [ ] I have cleaned up my tasks on Teams and have added tasks for future work on my project.
- [x] The Team front page reflects the current stage of my work.
- [x] I have a list of potential publication venues for my work. I have uploaded it to my individual directory.
- [ ] I have uploaded all of my references to the __________ folder on Zotero. Each reference includes a "note" field that lists my thoughts for the paper.
  - I was having difficulties getting into my Zotero account from my personal computer and will update Zotero once I am in the lab.
- [ ] I have uploaded my semester report to my individual directory on OneDrive.
  - Also in https://github.com/ryancaudillo/FS2026Report
- [ ] I have updated my Outlook calendar to reflect my schedule for next semester. Any flexible engagements are marked as such so they won't interfere with scheduling of group meetings.
  - My Outlook calendar is waiting on my final spring class schedule; I'll update it once that's set.
- [ ] I have completed the end-of-semester survey on Teams.

## Intellectual merit of your research

**Added to the body of knowledge:**
- Shap AAA: a probe that reads and edits attention in LLMs, the measurement that census facts get only 5 to 7% of the attention, and first steering results.
- SSL-HAN: masked pretraining of our HAN improves EKG diagnosis with few labels and keeps per-beat explanations.

**How it differs:**
- Shap AAA: existing methods scale attention by a fixed amount (PASTA) or a learned one (TaSc), or edit hidden states (GrAInS). We set attention from Shapley values for both accuracy and fairness.
- SSL-HAN: other EKG pretraining uses large transformers. Ours keeps a beat-by-beat model.

**Scientific use:**
- Shap AAA: tests whether an explanation method can act as an inductive bias (an assumption built into the model about where its focus should be), making predictions fairer while keeping accuracy.
- SSL-HAN: tests how far unlabeled EKGs can stand in for expert labels.

## Broader impact of your research

**Why people should care:**
- Shap AAA: AI already scores people for loans, jobs and health care, and its explanations should match how it decided.
- SSL-HAN: labeled EKGs need a cardiologist's time, so getting more from few labels matters.

**Impact on society:**
- Shap AAA: explanations that match decisions let people see why they got a score.
- SSL-HAN: per-beat scores let a doctor check which heartbeats drove a diagnosis. Some programs already run EKGs through a model first and forward high scores to a cardiologist, and per-beat scores would make that check easier.
