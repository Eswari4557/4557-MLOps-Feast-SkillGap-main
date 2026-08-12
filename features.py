
from datetime import timedelta

from feast import Project, Entity, FeatureView, Field
from feast.types import Float32
from feast.infra.offline_stores.file_source import FileSource


# =========================================================
# PROJECT
# =========================================================

project = Project(
    name="skill_gap_feast",
    description="Curriculum-Industry Skill Gap Feature Store"
)


# =========================================================
# ENTITY
# =========================================================

student = Entity(
    name="student",
    join_keys=["REG NUMBER"],
    description="Student identified by registration number"
)


# =========================================================
# DATA SOURCE
# =========================================================

skill_gap_source = FileSource(
    path="/content/data/skill_gap_features.parquet",
    timestamp_field="event_timestamp"
)


# =========================================================
# FEATURE VIEW
# =========================================================

student_skill_gap_features = FeatureView(
    name="student_skill_gap_features",

    entities=[student],

    ttl=timedelta(days=365),

    schema=[
        Field(
            name="Student Skill Level",
            dtype=Float32
        ),

        Field(
            name="Required Skill Level",
            dtype=Float32
        ),

        Field(
            name="Skill Gap",
            dtype=Float32
        ),

        Field(
            name="Industry Relevance Score",
            dtype=Float32
        ),

        Field(
            name="Learning Exposure Score",
            dtype=Float32
        ),

        Field(
            name="Project Experience",
            dtype=Float32
        ),
    ],

    source=skill_gap_source,
)
