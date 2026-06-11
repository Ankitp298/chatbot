import json
from pathlib import Path


class TrainingDataService:

    FILE_PATH = "data/training_data.json"

    @staticmethod
    def save(question, sql):

        data = []

        path = Path(TrainingDataService.FILE_PATH)

        # file exists and not empty
        if path.exists() and path.stat().st_size > 0:

            try:
                with open(path, "r", encoding="utf-8") as file:
                    data = json.load(file)

            except json.JSONDecodeError:
                data = []

        data.append({
            "question": question,
            "sql": sql
        })

        with open(path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)