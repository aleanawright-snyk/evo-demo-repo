"""
Custom internal 'Skill' loading convention, modeled on Anthropic's Agent
Skills format (SKILL.md with YAML frontmatter). This is a proprietary
pattern Evo's generic scanners won't recognize out of the box -- it's a
good candidate to accept via Custom Discovery so it becomes a tenant-scoped
detection rule.
"""
import os
import yaml
import glob

SKILLS_DIR = os.path.join(os.path.dirname(__file__))


def load_skills():
    skills = []
    for path in glob.glob(os.path.join(SKILLS_DIR, "*", "SKILL.md")):
        with open(path) as f:
            content = f.read()
        if content.startswith("---"):
            _, frontmatter, body = content.split("---", 2)
            meta = yaml.safe_load(frontmatter)
            skills.append({"meta": meta, "body": body.strip(), "path": path})
    return skills


if __name__ == "__main__":
    for skill in load_skills():
        print(skill["meta"]["name"], "->", skill["meta"]["description"])
