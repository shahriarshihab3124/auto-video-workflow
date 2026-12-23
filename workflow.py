import os
import json
from datetime import datetime

class VideoWorkflowManager:
    def __init__(self, project_name, output_dir="output"):
        self.project_name = project_name
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def create_scene_config(self, scenes):
        config = {
            "project": self.project_name,
            "created_at": datetime.now().isoformat(),
            "total_scenes": len(scenes),
            "scenes": scenes
        }
        config_path = os.path.join(self.output_dir, "scene_config.json")
        with open(config_path, "w", encoding="utf-8") as f:
            json.dump(config, f, indent=4)
        print(f"Configuration saved to {config_path}")

if __name__ == "__main__":
    manager = VideoWorkflowManager("Demo_Automation")
    sample_scenes = [
        {"id": 1, "duration": 10, "voiceover": "Welcome to automated video creation."},
        {"id": 2, "duration": 15, "voiceover": "Streamlining rendering and audio sync."}
    ]
    manager.create_scene_config(sample_scenes)
