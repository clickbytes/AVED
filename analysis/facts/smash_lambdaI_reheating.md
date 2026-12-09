# Facts from arXiv:1610.01639 (LaTeX source) for iteration 0.2

> Quoted passages are the words of their authors, cited where they appear; they are not covered by this repository's CC0 dedication.

Reading level: full text of the passages quoted, by a mid-tier model, 2026-12-09; not reviewed.

Source file: `external/arxiv/1610.01639/SMASHJCAP_re3vised.tex`. All line numbers refer to that file. Quotes are verbatim LaTeX (some very long lines are shortened with `[...]`). "Reader's note" marks anything not in the source.

---

## PART A - the Standard Model instability scale Lambda_I

### A1. Where Lambda_I is defined or used

**Answer.** Lambda_I is defined as the scale at which the running SM Higgs quartic coupling crosses zero (not an effective-potential criterion as such). The paper says the "SM Higgs quartic coupling crosses zero" (l. 912) and, in the figure caption, "becomes negative" (l. 921). It is the SM quartic, called $\bar\lambda_H$ in SMASH notation, that is meant. In the SMASH discussion, $\Lambda_I$ is then used as a comparison scale for the threshold mechanism (l. 1026, 1122, 1147-1150) and for illustrating SM-like running of $\tilde\lambda_H$ (l. 1214). Lambda_h is a different scale, defined by $\Lambda_h^2=\lambda_{H\sigma}v_\sigma^2/\lambda_H$ (l. 1047).

**Quotes.**

- l. 912 (definition, in section "Vacuum stability"): "It is well known that in the SM the top Yukawa coupling can drive the Higgs quartic coupling to negative values. Indeed, with the current central values of the Higgs and top quark masses~\cite{Aad:2015zhl,ATLAS:2014wva}, the effective SM potential becomes negative at large Higgs values, see e.g.\ \cite{Degrassi:2012ry,Buttazzo:2013uya,Bednyakov:2015sca}. We show in Figure~\ref{fig:LambdaI} the instability scale $\Lambda_I$ at which the SM Higgs quartic coupling crosses zero, as a function of the top mass, for fixed $m_h=125.09$ GeV."
- l. 921 (caption): "The instability scale $\Lambda_I$ at which the SM Higgs quartic coupling becomes negative as a function of the top mass, for $m_h=125.09$ GeV. [...] The curves have been obtained using the tree-level potential, improved by two-loop RGEs."
- l. 185 (introduction): "A new intermediate scale $v_\sigma$ [...] of order $v_\sigma\sim\Lambda_I \sim 10^{11}$ GeV, is extremely suggestive."
- l. 182 (introduction, mass of rho): "its mass $m_\rho^2\sim\lambda_\sigma v_\sigma^2$ is large but smaller than $\Lambda_I$. When $\rho$ is integrated out at low energies, {$\lambda_{H\sigma}$} gives a negative contribution to the Higgs quartic coupling."
- l. 808 (inflation section): "With the current central values of the top and Higgs mass measurements, $\lambda_H$ is actually negative above a field value $\Lambda_I\sim 10^{11}$ GeV (see Fig. \ref{fig:LambdaI}), which  makes HI inconsistent."
- l. 1026: "Of course, a necessary requirement for the threshold mechanism to work is that the matching scale $m_\rho$ must be smaller than the SM instability scale $\Lambda_I$."
- l. 1122: `\Lambda_I>\sqrt{2}\Lambda_h\,.` (condition for stability when $\tilde\lambda_H$ runs as in the SM and $\lambda_{H\sigma}>0$; l. 1118-1124).
- l. 1129: "starting from values of $m_h$ and $m_t$ for which the Higgs quartic coupling turns negative at $\Lambda_I$ in the SM."
- l. 1147-1150: "Whenever $\tilde\lambda_H$, which matches the SM quartic at low scales, also runs as in the SM, stability in the $h$ direction also requires $\Lambda_I> \sqrt{2} \Lambda_h$, see \eq{stability0}. This leads to an upper limit on $\lambda_{H\sigma}$, [...] \lambda_{H\sigma}(\Lambda_h) \lesssim {\frac{\lambda_H(\Lambda_h)}{2}}\(\frac{\Lambda_I}{f_A}\)^2 ."
- l. 1214: "On the left one, $\delta\sim10^{-2}$ and $\tilde\lambda_H$ has a SM-like running, becoming negative  for $h>\Lambda_I$, while $\lambda_H$ stays positive thanks to the threshold correction."
- l. 1277: see A2.

**Not found / unclear.** The paper never writes a formula "$\bar\lambda_H(\Lambda_I)=0$" in a displayed equation; the definition is verbal only (l. 912, 921). The figure caption says "tree-level potential, improved by two-loop RGEs", while l. 912 says "SM Higgs quartic coupling crosses zero". These agree only if the quartic of that tree-level improved potential is meant; the paper does not state this explicitly. Also, the value $\Lambda_I\sim10^{11}$ GeV at l. 185 and l. 808 differs from $6.5\times10^{12}$ GeV at l. 1277 (for $m_t=172.38$); the text at l. 185/808 is described only as "current central values" with no number for $m_t$.

---

### A2. The sentence with m_t = 172.38 and Lambda_I = 6.5e12

**Answer.** For the illustrative scan of the $h$-direction stability, they fix $m_t=172.38$ GeV and state that this "corresponds to $\Lambda_I\simeq 6.5\times 10^{12}$ GeV". No other derivation of this number is given beside the Fig. LambdaI curve. Note this is far above the $10^{11}$ GeV quoted in the introduction.

**Quotes (l. 1267-1286; the key sentence is l. 1277).**

l. 1269: "For simplicity, we performed first a four-parameter scan, varying $(\lambda_\sigma, \lambda_{H\sigma}, Y_{11}, f_A)$ with $\lambda_{H\sigma}>0$ setting $y=Y_{11}=Y_{33}/3=Y_{22}/3$ (and fixing the rest of the parameters as described above), such that all the (dangerous) negative Yukawa contributions are encoded in the single parameter $Y_{11}$. We choose a normal hierarchy for the light neutrinos, and checked that the resulting figures are essentially identical if an inverted hierarchy is chosen instead."

l. 1271: "The plots in Figure \ref{fig:scan1} show the regions in the plane $(Y_{11},\lambda_\sigma)$  corresponding to stability in the $\rho$ direction,  for $m_t=172.38$ GeV."

l. 1273 (end): "We have chosen to show models stable up to $30 M_P$, which is always above our requirements for inflation, see Figure \ref{fig:chi2} upper right."

l. 1274: "Models for which with  $\lambda_\sigma$ runs by more than 30\% between these scales of more than are indicated by an arrow which starts at the value $\lambda_\sigma(m_\rho)$ (and points to the left). We see that only models with the largest Yukawas compatible with stability can run so much."

l. 1277: "The plots in Figure \ref{fig:scan1_2} show several aspects of the stability requirement in the $h$ direction in four different planes of the parameter space. Again, for the purpose of illustration, the top quark mass $m_t$ was fixed at $172.38$ GeV, which corresponds to $\Lambda_I\simeq 6.5\times 10^{12}$ GeV. Similar figures are obtained for higher values of $m_t$. All the dots in these plots represent stable models. First, orange dots have $\tilde\lambda_H>0$ for scales up to $30 M_P$. Instead, blue points have $\tilde\lambda_H$ becoming negative for scales larger than $\sim \Lambda_h$, but  with $\lambda_H$ remaining positive up to $30 M_P$. [...]"

l. 1279-1286: figure environment for `fa_mt_1e8_filled.pdf` / `fa_mt_5e8_filled.pdf`.

**Not found / unclear.** The text does not say which $\alpha_s$, $m_h$ or loop order give exactly $6.5\times10^{12}$ for $m_t=172.38$ beyond the A3/A4 statements. The "threshold mechanism" discussion that precedes it is at l. 990-1026.

---

### A3. Loop order and matching for the SM couplings

**Answer.** SM parameters are run with two-loop RGEs from the top mass scale up to $m_\rho=\sqrt{2\lambda_\sigma}f_A$ (l. 1265). The top Yukawa is obtained from $m_t$ with one-loop electroweak corrections (Hempfling-Kniehl) and three-loop strong corrections at the scale $m_t$. The Higgs VEV comes from one-loop electroweak matching, and the Higgs quartic and quadratic couplings come from the two-loop effective potential, tuned to give the correct pole Higgs mass. Beta functions are $\overline{\rm MS}$, Landau gauge. They compare with the Bednyakov et al. calculation but do not use it directly.

**Quotes.**

- l. 912: "Our results are compatible within these bands with the state-of-the art calculation of \cite{Bednyakov:2015sca}, which includes further two-loop electroweak corrections in the determination of the top Yukawa coupling from the experimental measurements of the top mass, $m_t$."
- l. 921: "The curves have been obtained using the tree-level potential, improved by two-loop RGEs."
- l. 1245: "The remaining couplings are determined by matching relations with the SM at the scale $f_A$. On the SM side, we impose $m_h=125.09$ GeV, following from the latest ATLAS and CMS combination \cite{Aad:2015zhl}. [...] The gauge and Yukawa couplings are fixed using the latest Particle Data Group listings \cite{Agashe:2014kda}. In the determination of the top Yukawa from the top mass we include one-loop electroweak corrections \cite{Hempfling:1994ar} as well as three-loop strong coupling corrections at the scale $m_t$ \cite{Chetyrkin:1999qi,Melnikov:2000qh}."
- l. 1247-1248: "The Higgs VEV is determined from the Fermi constant using the one-loop electroweak matching relations of reference~\cite{Hempfling:1994ar}, while the Higgs quartic and quadratic couplings are determined by using the two-loop effective potential, requiring it to be minimised at the Higgs VEV,\footnote{This is equivalent to setting the Higgs tadpole diagrams to zero.} and demanding that one gets the correct pole Higgs mass from the self-energy. The latter is obtained from the second derivative of the effective potential supplemented by a one-loop finite momentum correction, as discussed for example in  reference~\cite{Degrassi:2012ry}."
- l. 1265: "Once the SM parameters are known, they are run with two-loop RG equations up to the scale $m_\rho=\sqrt{2\lambda_\sigma} f_A$. At that scale, the couplings shared with the SMASH model are matched across the threshold. We go beyond the matching of equation~\eqref{eq:treematching} by doing the matching at one-loop."
- l. 1267: "Once the SMASH couplings are determined at the scale $f_A$, the RG equations are solved with two-loop precision, including full flavour-mixing and complex phases for the neutrino couplings $F_{ij},Y_{ij}$."
- l. 2363: "Here we collect formulae for the two-loop RG equations in SMASH. The beta functions are valid in the $\overline{\rm MS}$ scheme, in the Landau gauge, and have been obtained from the results for general theories in references~\cite{Machacek:1983tz,Machacek:1983fi,Machacek:1984zw,Luo:2002ti}."
- l. 1142 (one-loop only for one figure): "the minimum $\delta$ that is needed as a function of $m_t$ is shown in Figure~\ref{fig:mindelta} (left), obtained with one-loop RGEs."

**Not found / unclear.** No three-loop SM RGEs for $\lambda$, $y_t$, $g_3$ are mentioned (the three-loop item is only the strong correction in the $m_t \to y_t$ conversion). The text does not state how $\lambda_H$ at the top mass is matched for the Fig. LambdaI curve in particular (that figure says "tree-level potential, improved by two-loop RGEs", l. 921). Buttazzo et al. is cited only as a reference for instability (l. 912), not as the source of boundary conditions. The pole-versus-MS-bar treatment of $m_t$ is not discussed beyond "determination of the top Yukawa from the top mass" (l. 1245). The paper does not give an NNLO matching of $\lambda$ or $y_t$.

---

### A4. Input values: m_h, alpha_s, m_W / M_Z, m_t range

**Answer.** $m_h=125.09$ GeV; $\alpha_s(m_Z)=0.1185\pm0.0006$; $m_t$ central values 173.34 GeV (Tevatron + LHC combination) and 172.38 GeV (CMS combination), with a broader range $171<m_t/{\rm GeV}<175$ for the stability scans. $m_W$ and $M_Z$ values are not given in the text (the gauge couplings are "fixed using the latest Particle Data Group listings").

**Quotes.**

- l. 912: "for fixed $m_h=125.09$ GeV. We show in blue the  uncertainty bands due to the dominant experimental error in the measurement of $\alpha_s(m_Z)=0.1185\pm0.0006$ \cite{Agashe:2014kda}. [...] The two-sigma band due to the effect of varying $m_h$ within its experimental error, although not shown in Figure \ref{fig:LambdaI}, roughly overlaps with the one-sigma contour associated to $\alpha_s(m_Z)$."
- l. 921: "The orange shades correspond to the one and two-sigma uncertainties of the combined  measurement of the top quark's mass in reference \cite{ATLAS:2014wva}."
- l. 1245: "we impose $m_h=125.09$ GeV [...] For the top mass, we first focus on two representative values: $m_t=173.34$ GeV, taken from a joint Tevatron and LHC combination \cite{ATLAS:2014wva}, or $m_t=172.38$ from the latest combined CMS analysis \cite{CMS:2014hta} and consider only later a broader range. The gauge and Yukawa couplings are fixed using the latest Particle Data Group listings \cite{Agashe:2014kda}."
- l. 1157: "for $171<m_t/{\rm GeV}<175$ and  $\lambda_\sigma$ in the range required for predictive HSI".
- l. 1138: "$\bar \lambda_{H}(m_h)=0.132 = \lambda_{H}(m_h)-\delta(m_h)$, where we have chosen $m_h=125.09$ GeV."

**Not found / unclear.** Values of $m_W$ or $M_Z$ are not in the text. The $m_t$ range plotted in Fig. LambdaI is not stated in the caption (only the figure file name `LambdaI.pdf`). The text uses the "Fermi constant" ($v=246$ GeV at l. 185) for the Higgs VEV but no number for $G_F$ is quoted other than via $v=246$ GeV.

---

### A5. Figure caption for Lambda_I vs m_t

**Answer.** Fig. `fig:LambdaI` (file `LambdaI.pdf`, l. 919-922) shows $\Lambda_I$ vs $m_t$ with $m_h=125.09$ GeV. The caption gives no numerical values. Numbers about $\Lambda_I$ appear elsewhere in the text: $\sim10^{11}$ GeV (l. 185, 808), $6.5\times10^{12}$ GeV for $m_t=172.38$ GeV (l. 1277).

**Quotes.**

- l. 919: `\includegraphics[width=0.6\textwidth]{LambdaI.pdf}`
- l. 921: "\caption{  \small The instability scale $\Lambda_I$ at which the SM Higgs quartic coupling becomes negative as a function of the top mass, for $m_h=125.09$ GeV. We show the deviations corresponding to varying $\alpha_s(m_Z)$ within its one (darker blue shade) and two-sigma (lighter blue shade) experimental uncertainties. The orange shades correspond to the one and two-sigma uncertainties of the combined  measurement of the top quark's mass in reference \cite{ATLAS:2014wva}. The curves have been obtained using the tree-level potential, improved by two-loop RGEs.}"
- l. 922: `\label{fig:LambdaI}`

**Not found / unclear.** The numbers in the plot itself (the curve) cannot be read from the LaTeX. A reviewer needs to open `LambdaI.pdf` if curve values are required.

---

## PART B - reheating and PQ restoration (HHSI is lambda_{H sigma} < 0)

### B1. Reheating temperature for HHSI and HSI

**Answer.** HSI: $T_R\sim10^7$ GeV (formula l. 1566), assuming instant thermalisation after $\rho$ decays into Higgses once decays open after the PQ breaking, with equipartition of energy between $\rho$ and the axion. HHSI: a non-thermal estimate gives $T_R\sim10^9$ GeV (l. 1697-1700, without backreaction, linear growth of fermion energy); with thermal enhancement and a numerical solution of the Boltzmann system, $T_R\sim10^{10}$ GeV for $\lambda_{10}=4.7$, $\delta_3=1$ ($\xi_\sigma\sim1$) (l. 1771). The summary repeats $T_R\sim10^{10}$ GeV for $\delta\sim0.05$ and $\lambda\sim10^{-10}$ (l. 2195).

**Quotes.**

- l. 1451 (preview): "In the HHSI case, the induced masses of the gauge bosons are not affected by $\sigma$ fluctuations and keep oscillating, so that particle production can be maintained and reheating temperatures $\sim 10^{10}$ GeV {(which are larger than in HSI, where they are $\sim 10^7$ GeV)} can be achieved."
- HSI assumption, l. 1563: "Assuming instant thermalisation with a relativistic thermal bath containing all the SM degrees of freedom, {we obtain} the following estimate of the reheating temperature:" followed at l. 1566 by `T_R\sim 10^7 \frac{f_{11}\lambda_{10}^{3/8}}{\kappa_{100}^{1/4}\, \delta_3^{1/8}}\quad {\rm GeV}.`
- HSI definitions, l. 1559: `\lambda_{10}=\frac{\lambda_\sigma}{10^{-10}}  \quad ; \quad \delta_{3}=\frac{\delta}{0.03 }\quad ; \quad f_{11}=\frac{f_A}{10^{11}{\rm GeV}}.`
- HSI mechanism, l. 1563: "The preheating simulations showed an equipartition of the inflaton's energy so that half the total energy goes into {$\sigma$} excitations. [...] After  PQ breaking, the $\rho$ particles get a mass $m_\rho$ and their total energy when the decay opens can be estimated as $m_\rho n_\rho(\tau_{\rm dec})=m_\rho n_\rho(\tau_{\rm PQ}) (a(\tau_{\rm PQ})/a(\tau_{\rm dec}))^3$. After decay, all this energy is transferred into Higgses that subsequently thermalise with other particles."
- HHSI non-thermal estimate, l. 1695-1700: "Taking $g_*=124.5$ --corresponding to all SMASH particles in thermal equilibrium and behaving as a relativistic plasma-- and again neglecting backreaction effects (setting $F_p=1$) leads  to an estimate `T_{R} &\sim&   10^9\, {\rm GeV}\,  \lambda_{10}^{5/8}\,\tilde\delta_3^{5/8} Y(1,\gamma_c).` For typical SMASH parameters one would get a reheating temperature near $10^9$ GeV, which would be borderline compatible with vanilla leptogenesis, which requires RH neutrinos with thermal abundances and masses above $5\times10^8$ GeV"
- HHSI condition used for $T_R$, l. 1690-1691: "If this linear growth of the energy density of the produced fermions is maintained, one can estimate a reheating temperature by finding the moment at which the energies of the fermion bath and the inflaton background plus excitations coincide."
- HHSI numerical result, l. 1770-1771: "Solving equations \eqref{boltzman}, \eqref{eq:rhorp}, \eqref{eq:rhoinf} numerically   for conformal times beyond the fermion thermalisation time $\tau_{\rm eq}$, with an initial abundance of $\bar n_W$ set to zero at the first maximum of the inflaton, we can have more accurate estimates for the reheating temperature by again looking for the moment in which $\rho_\phi=\rho_f$. Figure \ref{fig:rhos} shows the resulting evolution of the energy densities for $\lambda_{10}=4.7$, $\delta_3=1$, corresponding to $\xi_\sigma\sim 1$. Equality of radiation densities is achieved for $\tau\sim 6\times10^5$, corresponding to a reheating temperature $T_R\sim 10^{10}{\rm GeV}.$"
- Summary, l. 2195-2196: "The reheating temperature in this case is predicted to be around {$T_R\sim  10^{10}$\,GeV, cf. Fig.\ \ref{fig:reheating} (bottom), for $\delta\sim 0.05$ (see Fig.~\ref{fig:mindelta}) and $\lambda\sim10^{-10}$ (which satisfy the requirements for stability and inflation)."
- Thermalisation setup, l. 1709-1714: thermalisation time $\tau_{\rm eq}\sim 2\times10^3F_p^{-1/2}(\tilde\delta_3/\lambda_{10})^{1/16}$ and "we will assume that after $\tau_{\rm eq}$ one ends up with a light particle bath with $g_\star=96.75$ relativistic degrees of freedom"; l. 1716: `T_{\rm eq} =  3 \times 10^{11}\, {\rm GeV}\,\times Y^{1/4}F_{p}^{5/8} \tilde\delta_3^{7/64}{\lambda_{10}}^{25/64} .`
- Definitions used in HHSI, l. 1610: "The mass of the gauge bosons in the zero mode background (see equation \eqref{eq:HHSImasses}) is determined by an effective coupling $\tilde g\equiv g^2|\lambda_{H\sigma}|/(4\lambda_{H})\gg \lambda_\sigma$"; l. 1644: "similarly defining $\tilde \delta_3\equiv \tilde g/0.03$".

**Not found / unclear.** No closed formula is given for the thermally enhanced HHSI $T_R$; only the numerical value $10^{10}$ GeV for the one benchmark and the plot (Fig. `reheating`, bottom, l. 1777-1785). Dependence on $\lambda_{H\sigma}$ in HHSI is only through $\tilde\delta_3$ ($\propto|\lambda_{H\sigma}|/\lambda_H$) and $\delta$. Assumptions of the numerical work: $g_\star=96.75$ for the thermal bath (l. 1714), $g_*=124.5$ for the non-thermal estimate (l. 1695), instantaneous crossing production (l. 1742), no Higgs fluctuation growth (l. 1761).

---

### B2. Conditions for PQ restoration: non-thermal and thermal

**Answer.** The paper claims two things. (i) Non-thermal restoration during preheating for both HSI and HHSI (the lattice simulation uses the HSI case, with HHSI said to be similar because the inflaton is mostly along $\sigma$). It happens for $f_A\lesssim4\times10^{16}$ GeV and, according to the text, "neglecting the effects of other fields" (the Higgs is argued not to matter, for either sign of $\lambda_{H\sigma}$, l. 1508). It does not depend on the Yukawas in the stated argument, which assumes the background is dominated by $\sigma$ and the other fields are irrelevant. (ii) Thermal restoration in HHSI additionally: $T_R\sim10^{10}$ GeV exceeds $T_c$. The paper says the non-thermal restoration is followed by a re-breaking at $\tau_{\rm PQ}$ and, for HHSI, a thermal restoration after reheating; both statements appear. The paper does not say HHSI restoration depends only on the thermal condition. The critical temperature formula depends on the Yukawas $Y_{ii}$ and $y$.

**Quotes.**

Non-thermal (preheating):
- l. 1451: "As will be seen {in the next subsection,} the efficient production of $\sigma$ excitations {does lead} to a {non-thermal} restoration of the PQ symmetry."
- l. 1456: "To simplify the treatment, here we will consider the HSI case. Since in HHSI the inflaton is mostly aligned with the $\sigma$ field, we expect similar results {regarding the production of} $\sigma$ excitations in both cases."
- l. 1466-1468: "With  initial conditions fixed by quantum uncertainties, the fluctuations {reach} $\langle F^2_{2}(x)\rangle \sim {\cal O}(1)$ around $\tau\sim 100$. [...] so that they also become ${\cal O}(1)$ at $\tau \sim 100$."
- l. 1470: "In order to confirm this picture and to check whether the PQ symmetry is indeed restored, we have performed lattice numerical simulations of the preheating stage following the work of \cite{Tkachev:1998dc}."
- l. 1477-1478: "Although one cannot speak of temperature yet, the PQ symmetry becomes effectively restored as the value of $\theta=\arctan\(\sigma_2/\sigma_1\)$ takes now random values between $-\pi$ and  $\pi$ in different regions of the Universe."
- l. 1503-1505 (assumptions and range): "We recall that our conclusion is based on neglecting $f_A$ in the inflaton potential and effects of the other fields. The first assumption is justified if around $\tau\sim 100$ the typical amplitude of the oscillations {$\langle |\phi(\tau=100)|^2\rangle\gg f_A^2$.} Using {$\langle |\phi(\tau=100)|^2\rangle\sim 0.5 \phi_{\rm end}^2/a^2$} and \eqref{eq:atau} we conclude that for $f_A \lesssim 4\times 10^{16}$ GeV the PQ symmetry gets restored."
- l. 1508 (other fields): "Fluctuations in the Higgs field are more strongly coupled to the inflaton {than} {those of} $\sigma_1,\sigma_2$ because {$|\lambda_{H\sigma}|\gg \lambda_\sigma$} in SMASH. Their exponential growth is faster, but it is quenched very early due to {the} large {Higgs} induced mass [...] Thus, the Higgs plays no significant role in the dynamics of the growth $\sigma$ fluctuations. This conclusion {holds} independently of the sign of  $\lambda_{H\sigma}$"
- l. 1398: "and the PQ symmetry (which had been non-thermally restored in the process), now gets broken, as we will  see later in detail."
- l. 1806: "We have already seen that in SMASH, the PQ symmetry is {first broken and then} restored non-thermally during preheating for $f_A\lesssim 4\times 10^{16}$ GeV."
- l. 2218 footnote: "We recall that in SMASH scenarios, the PQ symmetry is restored either nonthermally or thermally unless $f_A\gtrsim 10^{16}$ GeV, in which case the scenarios are ruled out by isocurvature constraints."

Thermal (T_c vs T_R):
- l. 1798: "At the typical reheating temperatures for predictive SMASH models, the amplitude of the inflaton's oscillations is such that the maximum values of the inflaton-induced masses for the RH neutrinos (assuming $Y_{ij}\sim 10^{-3}$) are precisely of the order of $T_R$, so that these particles will thermalise shortly after. The reheating temperatures allow for a thermal restoration of the PQ symmetry, since they exceed the value of the critical {temperature, cf. equation \eqref{eq:TC} in Appendix \ref{finiteT},} for quartic couplings in the window of predictive inflation in equation \eqref{inflationconstraint}, and within the stability window of $10^{-3}\lesssim\delta\lesssim10^{-1}$ (see Figure \ref{fig:mindelta})."
- l. 2328-2337 (appendix): "the critical temperature for the PQ phase transition --that is, the temperature below which the potential restricted to the $\sigma$ axis develops a minimum-- has a lower bound in stabilised models given by `\frac{T_c}{f_A}\gtrsim 2\lambda_\sigma^{1/4},\quad \text{stable models,}\quad Y_{33}\sim Y_{22}\sim 3Y_{11}\sim3 y,` `\frac{T_c}{f_A}\gtrsim \lambda_\sigma^{1/4},\quad \text{stable models,}\quad Y_{33}\sim Y_{22}\sim Y_{11}\sim  y.` The transition turns out to be second order."
- l. 2338-2340: "In the high-T expansion, the critical temperature is given by `\frac{T_c}{f_A}=\frac{2\sqrt{6\lambda_\sigma}}{\sqrt{8(\lambda_\sigma+\lambda_{H\sigma})+\sum_i Y^2_{ii}+6 y^2}}.`"
- l. 2342-2343: "The value of $T_c/f_A$ will be minimal for the largest values of the Yukawas $Y_{ij}$ allowed by stability."
- l. 2324 (thermal mass used): `\Delta \mu^2_\sigma=&\left(\frac{\lambda_\sigma}{3}+\frac{\lambda_{H\sigma}}{3}+\frac{y^2}{4}+\sum_i\frac{Y_{ii}^2}{24}\right)T^2`
- l. 2198: "Such temperature ensures a thermal restoration of the PQ symmetry for the relevant region of parameter space, since the critical temperature $T_c$ of the PQ phase transition goes as ${T_c}/{v_\sigma}\simeq{2\sqrt{6\lambda_\sigma}}/{\sqrt{8(\lambda_\sigma+\lambda_{H\sigma})+\sum_i Y^2_{ii}+6 y^2}}$"
- l. 2099: "The large reheating temperatures in HHSI ensure a thermal restoration of the PQ symmetry."
- l. 2047: for HSI, "the reheating temperature \eqref{eq:HSITR} is {smaller than $T_A^{\rm dec}$"; and in the same place "(since otherwise the symmetry is restored and there is no Goldstone)".

**Not found / unclear.** The paper nowhere gives a numerical comparison of $T_c$ vs $T_R$ for a specific benchmark; it asserts that $T_R\sim10^{10}$ GeV "exceeds" $T_c$ for the stated couplings window (l. 1798). With the bounds above $T_c\gtrsim(\lambda_\sigma^{1/4}\text{ to }2\lambda_\sigma^{1/4})f_A$; for $\lambda_\sigma\sim10^{-10}$ and $f_A\sim10^{11}$ GeV this is about $3\times10^{8}$ to $6\times10^{8}$ GeV (reader's note, not in the source: arithmetic from the quoted formula, $\lambda_\sigma^{1/4}=10^{-2.5}\approx3.2\times10^{-3}$). The source does not say whether the non-thermal restoration survives the later PQ re-breaking at $\tau_{\rm PQ}$ in HHSI (the text says for HSI that PQ is broken again at $\tau_{\rm PQ}$ and then, for HHSI, thermally restored after reheating; the broken-then-restored sequence is implied by l. 1398, 1806 and 2099-2103 but not spelled out in one sentence). Also: the non-thermal argument (l. 1503-1508) is expressly conditional on neglecting the other fields; in HHSI the paper does show that gauge bosons and tops matter for reheating, but does not re-check the preheating restoration with the Yukawas switched on.

---

### B3. If PQ is not restored: isocurvature bounds, f_A upper limit

**Answer.** If PQ is never restored (which in SMASH would require $f_A\gtrsim4\times10^{16}$ GeV), axion fluctuations from inflation are imprinted as isocurvature modes; with the Planck bound $r_i<0.037$ at 95% CL this requires $f_A<1.4\times10^{14}$ GeV, which rules out the non-restored scenario entirely. For $f_A\lesssim10^{14}$ GeV the PQ symmetry is therefore restored in SMASH.

**Quotes.**

- l. 1359: "If not, {both smaller and larger values of $f_A$ can be allowed}, but {axion isocurvature constraints must be respected.}"
- l. 1806-1807: "For larger $f_A$ values, the inflaton {would settle} to $\rho\sim f_A$  after a few oscillations in the quartic regime and there is no time for PQ breaking. [...] this case is killed by overabundance of DM, and if it were not, it would nevertheless be ruled out by producing too large isocurvature perturbations in the CMB"
- l. 1924-1925: "If the PQ symmetry is broken during inflation and never restored afterwards, {which is the case in SMASH for $f_A\gtrsim 4\times 10^{16}$ GeV,} only re-alignment contributes to the dark matter density"
- l. 1955: "However, {in this case} the quantum  fluctuations of the axion acquired during inflation are not erased afterwards and would be imprinted as isocurvature fluctuations in the anisotropies of the temperature of the CMB [...] which are {strongly} constrained by Planck"
- l. 2000-2004: "Planck constraints the fraction of isocurvature {perturbations} in the power spectrum \cite{Ade:2015lrj}, `r_i \equiv \frac{{\mathcal P}_i(k)}{{\mathcal P}_s(k)+{\mathcal P}_i(k)}\bigg|_{k=k_0} < 0.037, \hspace{3ex} {\rm at\ } 95\%\  {\rm CL\  and\  a\ scale\ } k_0 = 0.05\  {\rm Mpc}^{-1}`"
- l. 2026-2036: `r_i \simeq 500 \frac{\sigma_\theta^2}{10^{-13}}\{ ... \}`; "Since $\sigma^2_\theta>0.6\times 10^{-13}$, as it follows from fitting the observed $n_s$, {see} Fig.~\ref{fig:chi2_2}, the isocurvature constraint \eqref{def:isocurvature_fraction} implies `f_A < 1.4\times 10^{14}\, {\rm GeV}.`"
- l. 2038: "We emphasise that this is a conservative 95\% C.L.\ {limit} that corresponds to the largest values {of $n_s$.} {Importantly,} this rules out {entirely the possibility of having the PQ symmetry not restored} after inflation {(which would require $f_A\gtrsim 4\times 10^{16}$ GeV)."
- l. 1349 footnote (scan figure): "The right red band is the region {$f_A>1.2\times10^{11}$} GeV, for which the right axion dark matter abundance can happen only if the PQ symmetry is not restored after inflation.\footnote{Points in this region have to satisfy specific isocurvature constraints that depend on the Hubble scale during inflation.}"

**Not found / unclear.** There is an internal tension: the scan-figure text (l. 1349) says that for $f_A>1.2\times10^{11}$ GeV axion DM can be right only if PQ is not restored, but the isocurvature section (l. 2038) says non-restoration is ruled out ($f_A<1.4\times10^{14}$ GeV is needed and non-restoration needs $f_A\gtrsim4\times10^{16}$ GeV). The paper does not reconcile these in so many words; the later section says DM then comes from re-alignment plus strings (l. 2038). The derivation of $\sigma_\theta^2>0.6\times10^{-13}$ relies on Fig. `chi2_2` and the CMB fit (l. 1983-1989); the figure data are not in the text. The bound $f_A<1.4\times10^{14}$ GeV assumes all dark matter is axions (l. 1991).

---

### B4. Delta N_eff prediction and its assumptions

**Answer.** HSI: $\Delta N_{\rm eff}$ between 0.35 and 1.6 (formula l. 1588-1592), assuming axions from the $\rho$/axion equipartition never thermalise with the SM; this is in conflict with Planck, $N_\nu^{\rm eff}=3.04\pm0.18$, so HSI is declared in conflict. HHSI: axions thermalise (because $T_R>T_A^{\rm dec}$) and give $\Delta N_\nu^{\rm eff}\simeq0.0268\,(427/4/g_{*s}(T_A^{\rm dec}))^{4/3}$, quoted as $\simeq0.03$ in the summary.

**Quotes.**

- l. 1569: "The above estimate is based on the energy equipartition between $\rho$ and axion excitations. This means that there is a relativistic gas of axion particles that can contribute to the effective number of neutrino species, $N_{\rm eff}$."
- l. 1569-1570: "All the $\rho$ particles decay into SM degrees of freedom, which reheat to a temperature which is not enough to guarantee thermal equilibrium between the SM and axion radiation baths, see Sec.~\ref{sec:axionradiation}. Therefore the SM and axion radiation remain decoupled"
- l. 1587-1592: `\Delta N_{\rm eff}= \frac{\rho_A}{\rho_{1\nu}}= \frac{\rho_A/\rho_{\rm SM}}{\rho_{1\nu}/\rho_{\rm SM}}= \frac{\rho_A/\rho_{\rm SM}}{7.4}\simeq \left(\frac{\lambda_{10}\,\kappa_{100}^4}{\delta_3 f_{11}}\right)^{1/6}.`
- l. 1596-1597: "Using $\kappa_{100}\sim 1, \delta_3\sim 1, f_{11}\sim 0.6$ (see {Sec. \ref{dark_matter}),} $\Delta N_{\rm eff}$ lies in the interval $0.35-1.6$ in the SMASH range $\lambda_{10}\in(10^{-3},10)$. This range is mostly ruled out by the latest measurements from baryon acoustic oscillations and the CMB, which give the constraint $N_\nu^{\rm eff} = 3.04 \pm 0.18$ at 68\% CL \cite{Ade:2015xua}. Thus, although it is borderline for $\lambda\sim 10^{-13}$ [...] we conclude that HSI inflation is in conflict with dark radiation constraints."
- l. 2043-2047: "{Relativistic axions equilibrate with the SM bath for temperatures larger than} `T_A^{\rm dec} \sim 1.7\times 10^9\ {\rm GeV} \left( \frac{f_A}{10^{11}\ {\rm GeV}}\right)^{2.246}` {as long as $T_A^{\rm dec}<T_c$ (since otherwise the symmetry is restored and there is no Goldstone)}. In SMASH {with} HSI, the reheating temperature \eqref{eq:HSITR} is {smaller than $T_A^{\rm dec}$. This means that the axions produced during reheating and the PQ symmetry restoration never thermalise and therefore lead to an amount of dark radiation \eqref{eq:HSINeff} which is typically in conflict with observations."
- l. 2049: "On the other hand, in HHSI the reheating temperature is {above $T_A^{\rm dec} $ so that the axions do thermalise in this case with the rest of the SM,} attaining the equilibrium abundance"
- l. 2062-2070: "SMASH thus predicts a Cosmic Axion Background Radiation (CABR) corresponding to an excess effective number of neutrinos, `\Delta N_\nu^{\rm eff} = \frac{4}{7} \left( \frac{T_A^0}{T_\nu^0}\right)^4 \simeq 0.0268\ \left( \frac{427/4}{g_{*s}(T_A^{\rm dec})} \right)^{4/3},` where $T_\nu^0 = T_0\, (4/11)^{1/3}$ [...] Future CMB polarisation experiments may be sensitive to this prediction"
- l. 2199-2200: "A thermal background of axions is produced at this stage and leads to dark radiation with a corresponding increase in the effective number of relativistic neutrino species of $\triangle N_\nu^{\rm eff}\simeq 0.03$, cf. equation \eqref{eq:delta_neff}. Although this is beyond the current accuracy of global fits to cosmological data, it may however be reached in the next decade by a stage-IV CMB polarisation experiment"
- l. 2195: "Importantly, we have shown that HSI inflation generically leads to an excess of dark radiation (cf. eqs.~\eqref{eq:HSITR}), which is incompatible with current observational bounds. This is because the reheating temperature is low ($\sim 10^7$ GeV) and the axions are never thermalised. For this reason, inflation in SMASH must be of HHSI type"

**Not found / unclear.** The HHSI value is conditional on $T_R>T_A^{\rm dec}$ (l. 2049), i.e. on the HHSI reheating estimate above; the paper gives no check of the number $g_{*s}(T_A^{\rm dec})$ beyond the SM benchmark $427/4$ (l. 2054-2056, with a footnote on $Q$ and $N_i$ adding degrees of freedom). The prefactor $0.0268$ at $g_{*s}=427/4$ is the quoted result; "$\simeq0.03$" is the summary rounding.

---

### B5. Validity range of lambda_{H sigma} or delta

**Answer.** Several ranges appear, none in a single place. $\delta\equiv\lambda_{H\sigma}^2/\lambda_\sigma$ must satisfy $\delta\lesssim0.1$ (perturbativity) and exceed a minimum $\delta_{\min}$ from stability (Fig. `mindelta`); the HHSI reheating text quotes $10^{-3}\lesssim\delta\lesssim10^{-1}$. $|\lambda_{H\sigma}|/\lambda_H\ll1$ is assumed throughout the HHSI reheating treatment (the small mixing). $|\lambda_{H\sigma}|\lesssim10^{-5}\sqrt{\lambda_\sigma\times10^9}$ roughly for low-scale vacuum stability.

**Quotes.**

- l. 1180-1184: "An upper limit for the values of the threshold correction $\delta$ can be obtained imposing perturbativity along the RG flow. [...] At low energies, this corresponds to `\delta\lesssim 0.1\,.`"
- l. 1212: "Predictive inflation demands $\lambda_\sigma$ to be in the window of \eqref{inflationconstraint}, while stability and perturbativity require $\delta\lesssim0.1$. Thus  $|\lambda_{H\sigma}|/\lambda_H\lesssim10^{-5}/\lambda_H$. [...] Thus $\lambda_{H\sigma}|/\lambda_H\ll1$, giving $b\sim1$ in equation \eqref{adef} and $\rho/h\gg1$ for the HHSI inflationary trajectory"
- l. 1798: "within the stability window of $10^{-3}\lesssim\delta\lesssim10^{-1}$ (see Figure \ref{fig:mindelta})."
- l. 1607: "It should be {recalled} that {the requirement of stability of the effective potential} disfavour HHSI realisations which are small deformations of {HSI}. This is because {stabilisation by means of the tree-level threshold effect} enforces a minimum of $|\lambda_{H\sigma}|$ {for a given $\lambda_\sigma$} (see {Figure} \ref{fig:mindelta}). {Therefore,} {typical} stable HHSI models lead to a post-inflationary history that is substantially different from that in {HSI.}{\footnote{Possible exceptions involve models which are stabilised by one-loop threshold contributions, which can happen for very small $\lambda_{H\sigma}$, see Fig.~\ref{fig:scan1_2}.}}"
- l. 1426: "For $\lambda_{H\sigma}<0$ the inflaton is a linear combination of $\sigma_1$ and the {Higgs, with a small} mixing angle {$|\lambda_{H\sigma}|/\lambda_H$.}" and the masses (l. 1437) $m^2_W=\frac{g^2}{4}\frac{|\lambda_{H\sigma}|}{\lambda_H}\phi^2$.
- l. 1610: "$\tilde g\equiv g^2|\lambda_{H\sigma}|/(4\lambda_{H})\gg \lambda_\sigma$"; l. 1634: "in the limit $\tilde g/\lambda\gg1$ ({as it is the case} for SMASH)".
- l. 944: "At this level, the condition \eq{cond1} implies $\lambda_{H\sigma} \lesssim 10^{-5}$ at low scales"; l. 984: "$|\lambda_{H\sigma}|<\sqrt{\lambda_\sigma\lambda_H}\sim 10^{-5}\sqrt{\lambda_\sigma\times 10^{9}}$".
- l. 1348: scan parameters "$y=6\times 10^{-4},\lambda_\sigma=4.7\times10^{-10},\lambda_{H\sigma}=2.2\times10^{-6}$" (that scan is for $\lambda_{H\sigma}>0$ type values; sign not stated at that line).
- l. 1182: `\label{eq:deltapert}`; l. 1185: "Notice that this regime of large $\delta$ is at the edge of violating the stability conditions."
- Benchmarks used in HHSI reheating: l. 1728 "$\xi_\sigma=1$, $\lambda_{10}=4.7$, $\delta_3=1$" (so $\delta=0.03$); l. 2196 "$\delta\sim 0.05$ [...] $\lambda\sim10^{-10}$".

**Not found / unclear.** The paper does not state one explicit validity window for $\lambda_{H\sigma}$ for the reheating conclusions; the closest are $10^{-3}\lesssim\delta\lesssim10^{-1}$ (l. 1798) and $|\lambda_{H\sigma}|\ll\lambda_H$ (l. 1212, 1426). The unit of $\delta_3=1$ is $\delta=0.03$ (l. 1559). $\delta<10^{-3}$ is not excluded in the text except via the "typical stable HHSI" caveat (l. 1607 footnote) and the apparent contradiction with Fig. `mindelta` (l. 1277).

---

## Things a reviewer should check by hand

1. Fig. LambdaI (`LambdaI.pdf`): read the curve to confirm $\Lambda_I\simeq6.5\times10^{12}$ GeV at $m_t=172.38$ GeV and compare with the $\sim10^{11}$ GeV quoted at l. 185 and l. 808; the LaTeX alone does not settle which is "the" instability scale for that $m_t$.
2. Whether "crosses zero" (l. 912) refers to the $\overline{\rm MS}$ running quartic with two-loop RGEs only (caption l. 921: "tree-level potential, improved by two-loop RGEs") or the full effective-potential instability; the paper does not say, and this matters for comparing with Buttazzo et al. NNLO values.
3. The SM matching: only one-loop EW and three-loop QCD are mentioned for $y_t$ (l. 1245), two-loop RGEs, and a two-loop effective potential for $\lambda$ (l. 1248); there is no NNLO matching statement. Check against the bibliography entries (l. 2768 Buttazzo, l. 4004 pole-mass relation).
4. B2: confirm that the paper claims non-thermal PQ restoration in HHSI only by analogy with the HSI lattice run (l. 1456) and without Yukawa effects (l. 1503), and that the thermal condition ($T_R>T_c$, l. 1798) is stated only qualitatively. Then decide whether the "regardless of the Yukawas" reading is supported (my reading: partly; the non-thermal argument ignores the Yukawas by assumption, and the thermal argument depends on them through $T_c$, l. 2340).
5. The tension at l. 1349 (non-restored scenario viable for $f_A>1.2\times10^{11}$ GeV with isocurvature constraints) versus l. 2038 (non-restoration fully ruled out; $f_A<1.4\times10^{14}$ GeV).
6. The $\Delta N_{\rm eff}\simeq0.03$ value depends on $g_{*s}(T_A^{\rm dec})$ (l. 2066) and on $T_R>T_A^{\rm dec}$ (l. 2049); neither is shown numerically for a benchmark.
7. The HHSI $T_R\sim10^{10}$ GeV (l. 1771) is a numerical result at one benchmark ($\lambda_{10}=4.7$, $\delta_3=1$) with several simplifications (instant crossing production, $g_\star=96.75$, no Higgs fluctuations); the analytic non-thermal estimate is $10^9$ GeV (l. 1697).
8. Long LaTeX lines 177, 182, 808, 912, 921, 1245-1248, 1277, 1569 were read from grep and Read output; line 177 was seen only as a grep hit (omitted as too long), so its use of $\Lambda_I$ was not read in full.
