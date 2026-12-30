
import sys
import os
import json
import platform

import numpy
import pandas
import matplotlib
import seaborn
import sklearn


def env_report():

    report = {
        "Python Version": sys.version,
        "Operating System": platform.system(),
        "CPU Count": os.cpu_count(),

        "Library Versions": {
            "NumPy": numpy.__version__,
            "Pandas": pandas.__version__,
            "Matplotlib": matplotlib.__version__,
            "Seaborn": seaborn.__version__,
            "Scikit-learn": sklearn.__version__
        }
    }

    return report


# Generate environment report
result = env_report()

# Display report
print(result)

# Save report as JSON
with open("env_report.json", "w") as file:
    json.dump(result, file, indent=4)

print("Environment report saved successfully!")
