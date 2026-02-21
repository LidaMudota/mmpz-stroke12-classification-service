# mmpz-stroke12-classification-service

## Команды для запуска

```powershell
cd D:\projects\mmpz-stroke12-classification-service
python -m venv .venv
```

```powershell
cd D:\projects\mmpz-stroke12-classification-service
.\.venv\Scripts\Activate.ps1
```

```powershell
cd D:\projects\mmpz-stroke12-classification-service
pip install fastapi "uvicorn[standard]" scikit-learn pandas joblib pydantic
```

```powershell
cd D:\projects\mmpz-stroke12-classification-service
python -m src.train --data data/healthcare-dataset-stroke-data.csv --out models/model.joblib
```

```powershell
cd D:\projects\mmpz-stroke12-classification-service
uvicorn src.app.main:app --reload
```

```powershell
Invoke-WebRequest http://127.0.0.1:8000/health | Select-Object -ExpandProperty Content
```

```powershell
Start-Process "http://127.0.0.1:8000/docs"
```

```powershell
Ctrl + C
```
