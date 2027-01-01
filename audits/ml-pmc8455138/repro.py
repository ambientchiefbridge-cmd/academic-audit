import csv, json
from collections import Counter
totals, clips, seen = Counter(), Counter(), set()
with open("data/frame_counts.csv", encoding="utf8") as f:
    for row in csv.DictReader(f):
        assert row["video_sha256"] not in seen
        seen.add(row["video_sha256"])
        assert int(row["video_frames"]) == int(row["label_rows"])
        clips[row["dataset"]] += 1
        totals[row["dataset"]] += int(row["label_rows"])
print(json.dumps({"declared_methods_run":dict(totals, clips=sum(clips.values()), **{"n-"+k:v for k,v in clips.items()})}))
