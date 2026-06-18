#!/usr/bin/env python3
"""Save Dryad CSV content extracted from preview (browser session).
Run after manually pasting preview TSV into data/raw/_preview_paste/ or use saved extracts.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"

SURVIVAL_TSV = """Regime\tPopulation\tMicrobiota\tReplicate\tMeanTimeToPupatoin\tProportionSurviving
control\tCTL1\tGF\tA\t23.23387097\t0.326
control\tCTL1\tGF\tB\t22.81428571\t0.184
control\tCTL1\tGF\tC\t22.85365854\t0.216
control\tCTL1\tFC\tA\t14.18636364\t0.579
control\tCTL1\tFC\tB\t14.0625\t0.463
control\tCTL1\tFC\tC\t12.28888889\t0.237
control\tCTL2\tGF\tA\t24.48076923\t0.130
control\tCTL2\tGF\tB\t25.44230769\t0.130
control\tCTL2\tGF\tC\t24.91071429\t0.140
control\tCTL2\tFC\tA\t13.30952381\t0.420
control\tCTL2\tFC\tB\t12.49180328\t0.305
control\tCTL2\tFC\tC\t12.81818182\t0.275
control\tCTL3\tGF\tA\t23.36\t0.135
control\tCTL3\tGF\tB\t24.95454545\t0.119
control\tCTL3\tGF\tC\t24.45238095\t0.227
control\tCTL3\tFC\tA\t14.3940678\t0.638
control\tCTL3\tFC\tB\t14.35087719\t0.616
control\tCTL3\tFC\tC\t14.27570093\t0.578
control\tCTL4\tGF\tA\t28.58064516\t0.163
control\tCTL4\tGF\tB\t28.47727273\t0.232
control\tCTL4\tGF\tC\t27.57352941\t0.179
control\tCTL4\tFC\tA\t13.609375\t0.505
control\tCTL4\tFC\tB\t12.61842105\t0.400
control\tCTL4\tFC\tC\t11.91176471\t0.179
control\tCTL5\tGF\tA\t24.75\t0.074
control\tCTL5\tGF\tB\t24\t0.068
control\tCTL5\tGF\tC\t24.8\t0.132
control\tCTL5\tFC\tA\t14.65416667\t0.632
control\tCTL5\tFC\tB\t13.74742268\t0.511
control\tCTL5\tFC\tC\t12.69565217\t0.363
control\tCTL6\tGF\tA\t27.76923077\t0.063
control\tCTL6\tGF\tB\t27.6\t0.049
control\tCTL6\tGF\tC\t29.6\t0.049
control\tCTL6\tFC\tA\t12.2238806\t0.327
control\tCTL6\tFC\tB\t12.23076923\t0.317
control\tCTL6\tFC\tC\t12.71333333\t0.366
selected\tSEL1\tGF\tA\t16.63888889\t0.369
selected\tSEL1\tGF\tB\t17.51\t0.488
selected\tSEL1\tGF\tC\t17.23255814\t0.420
selected\tSEL1\tFC\tA\t12.44021739\t0.449
selected\tSEL1\tFC\tB\t12.45327103\t0.522
selected\tSEL1\tFC\tC\t12.90265487\t0.551
selected\tSEL2\tGF\tA\t17.14351852\t0.568
selected\tSEL2\tGF\tB\t17.37373737\t0.521
selected\tSEL2\tGF\tC\t17.67431193\t0.574
selected\tSEL2\tFC\tA\t13.0962963\t0.711
selected\tSEL2\tFC\tB\t11.36507937\t0.332
selected\tSEL2\tFC\tC\t12.50847458\t0.621
selected\tSEL3\tGF\tA\t18.89545455\t0.579
selected\tSEL3\tGF\tB\t19.78\t0.263
selected\tSEL3\tGF\tC\t18.91666667\t0.663
selected\tSEL3\tFC\tA\t12.07731959\t0.511
selected\tSEL3\tFC\tB\t13.23553719\t0.637
selected\tSEL3\tFC\tC\t13.19158879\t0.563
selected\tSEL4\tGF\tA\t19.76265823\t0.752
selected\tSEL4\tGF\tB\t19.575\t0.571
selected\tSEL4\tGF\tC\t19.9245283\t0.505
selected\tSEL4\tFC\tA\t12.44166667\t0.571
selected\tSEL4\tFC\tB\t12.72881356\t0.562
selected\tSEL4\tFC\tC\t12.98148148\t0.643
selected\tSEL5\tGF\tA\t20.87974684\t0.416
selected\tSEL5\tGF\tB\t21.14516129\t0.326
selected\tSEL5\tGF\tC\t20.97468354\t0.416
selected\tSEL5\tFC\tA\t13.23140496\t0.637
selected\tSEL5\tFC\tB\t13.76277372\t0.721
selected\tSEL5\tFC\tC\t13.69354839\t0.816
selected\tSEL6\tGF\tA\t18.7752809\t0.468
selected\tSEL6\tGF\tB\t20.112\t0.658
selected\tSEL6\tGF\tC\t19.07307692\t0.684
selected\tSEL6\tFC\tA\t12.97727273\t0.463
selected\tSEL6\tFC\tB\t13.65048544\t0.542
selected\tSEL6\tFC\tC\t13.41176471\t0.537
"""

def main():
    RAW.mkdir(parents=True, exist_ok=True)
    out = RAW / "Survival_DevelopmentTime.csv"
    out.write_text(SURVIVAL_TSV.replace("\t", ","))
    print(f"Wrote {out} ({out.stat().st_size} bytes)")

if __name__ == "__main__":
    main()
