# Electron Yukawa sensitivity study

This is a reproducibility package for the companion working paper by Soumen Basak. The supplied manuscript credited Soumen Basak and Deepseek. The revision used ChatGPT for analysis, code and writing. It is for author and scientific review. No claim of priority is made.

## Run

Extract the archive, open a terminal in the extracted directory and run the following with Python 3.10 or newer. The analysis uses only the standard library. Run without optimization so assertions remain enabled.

    python analysis.py

This regenerates the CSVs and prints a summary. The included results.txt captures the reference run on Python 3.14. Numerical checks run before the CSVs are written. To rebuild the article on Windows with Segoe UI, Georgia and Times New Roman installed, use PyMuPDF (tested with 1.28.6) and run the commands below.

    python -m pip install pymupdf==1.28.6
    python paper.py

The typesetting script contains the editable paper text. Figures, the lower-limit table and the sensitivity table use analysis.py directly. Narrative numbers describe the reference calculation and should be updated if parameters change.

## Data dictionary

- thresholds.csv gives nuclear reaction energies, mass ratios and leading hydrogen binding energies at four selected electron masses. D is the deuteron nucleus, not the deuterium atom.
- ranks.csv gives the result for each interval of r = alpha / alpha0, energy cut and kinematic upper limit. The pp label selects positive pp Q. The no_free_capture label requires negative free capture Q. Endpoints have zero weight. The log area is in d ln r d ln m. Ranks range from 0 to 1. The 4th cutoff in each block is chosen by solving for a linear pp rank of 0.5.
- curves.csv gives Fig. 2 data at exponent increments of 0.01. A bisection on the integral, independent of this spacing, gives the crossings.
- results.txt records the tests, original box audit, critical energies and ranks. Floating-point rounding in the final digits may vary.

## Review record

The nuclear review identified direct prior work on variable electron masses in Barnes and Lewis, section 5. The geometry review reproduced both ranks for both caps and the 0.44956 eV pp crossing. A separate verification in analysis.py compares the linear mass integral to a closed form, doubles the quadrature resolution and checks the reduced-mass inversion, threshold signs and reference values. The bound on the capture rank follows separately from the median inequalities on page 4.

For the pp linear crossing, all lower endpoints are below M at the root for the three tabulated intervals. The equation reduces to mean(L) = 2M - A with the mean taken uniformly over log r. Inverting that logarithmic integral gives critical() in analysis.py. This formula requires that no slice be clipped at M. The function checks this condition.

## Input sources

There are no Monte Carlo observations or synthetic universes in this package. Tables are deterministic model calculations. Fixed reference inputs come from the following sources.

1. NIST 2022 CODATA, mass energy equivalents in MeV for electron, proton, neutron and deuteron, fine-structure constant, inverse and proton-electron ratio. https://physics.nist.gov/cuu/Constants/Table/allascii.txt
2. NIST hydrogen ionization energy (comparison only). https://physics.nist.gov/PhysRefData/Handbook/Tables/hydrogentable1.htm
3. Barnes and Lewis, 2017. See sections 2, 4 and 5 for pp, pep and stellar-model context. https://arxiv.org/abs/1703.07161
4. Borexino, 2012. Solar pep evidence in our universe. https://arxiv.org/abs/1110.3230
5. Donoghue, Dutta and Ross, 2006. Motivation for a log prior. https://arxiv.org/abs/hep-ph/0511219
6. Sandora, 2019. Context for typicality under different assumptions. https://arxiv.org/abs/1901.04614

The rounded 246 GeV scale, scan range and 0.1 eV scenario come from the supplied manuscript. The remaining cutoffs probe sensitivity. Reference checks are not independent validation of counterfactual stellar models. No detector data are fitted. The mass weighting is conditional on a simple selection rule and cannot measure the probability of life. A physical extension requires correlated nuclear inputs and stellar evolution.
