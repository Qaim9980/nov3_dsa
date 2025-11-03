# visualize_max_area.py

This repository contains `visualize_max_area.py`, a small script that animates the two-pointer solution for the "Container With Most Water" problem.

How to run (Windows PowerShell):

1. Create and activate a Python environment (recommended):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
```

2. Install requirements:

```powershell
python -m pip install -r "e:/Amazone Q/november/DSA/requirements.txt"
```

3. Run the visualization (uses a sample random height list):

```powershell
python "e:/Amazone Q/november/DSA/visualize_max_area.py"
```

4. Or provide your own heights and save an mp4/gif (saving requires ffmpeg or imagemagick):

```powershell
python "e:/Amazone Q/november/DSA/visualize_max_area.py" --heights "1,8,6,2,5,4,8,3,7" --interval 500
python "e:/Amazone Q/november/DSA/visualize_max_area.py" --save "output.mp4"
```

Notes:
- Saving to mp4 requires `ffmpeg` on your PATH. Saving to gif may require `imagemagick` depending on your matplotlib backend/version.
- If you plan to run multiple animations in sequence, consider increasing `--interval` or modifying the script.
