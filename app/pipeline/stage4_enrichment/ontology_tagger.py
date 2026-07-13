JEE_PHYSICS_ONTOLOGY = {
    "vectors": "Vectors",
    "kinematics": "Kinematics",
    "newtons_laws": "Newton's Laws of Motion",
    "friction": "Friction",
    "work_energy": "Work, Energy & Power",
    "momentum": "Momentum & Collisions",
    "rotation": "Rotational Motion",
    "gravitation": "Gravitation",
    "shm": "Simple Harmonic Motion",
    "waves": "Waves",
    "electrostatics": "Electrostatics",
    "capacitors": "Capacitors",
    "current_electricity": "Current Electricity",
}


class OntologyTagger:
    def __init__(self, ontology: dict[str, str] | None = None):
        self.ontology = ontology or JEE_PHYSICS_ONTOLOGY

    def tag(self, content: str) -> list[str]:
        content_lower = content.lower()
        matched = []
        for key, label in self.ontology.items():
            if key.replace("_", " ") in content_lower or key in content_lower:
                matched.append(label)
        return matched
