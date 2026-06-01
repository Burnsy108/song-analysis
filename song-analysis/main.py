import warnings
warnings.filterwarnings("ignore")

from processors.find_bpm import find_bpm
from processors.filegrabber import grabfile

y, sr = grabfile()
bpm = find_bpm(y, sr)

print(f"Estimated {bpm} bpm")

