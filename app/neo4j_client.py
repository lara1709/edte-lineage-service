import os

from neo4j import GraphDatabase


def create_driver():
    """Create a connection to the Neo4j database."""

    uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    username = os.getenv("NEO4J_USERNAME", "neo4j")
    password = os.getenv(
        "NEO4J_PASSWORD",
        "change_this_password_123",
    )

    driver = GraphDatabase.driver(
        uri,
        auth=(username, password),
    )

    return driver


RESOURCE_URN_CONSTRAINT = """
CREATE CONSTRAINT unique_resource_urn IF NOT EXISTS
FOR (r:Resource) REQUIRE r.urn IS UNIQUE
"""


def ensure_constraints(driver):
    """Create the uniqueness constraint on Resource.urn (safe to repeat)."""

    with driver.session() as session:
        session.run(RESOURCE_URN_CONSTRAINT)


def write_urn_node(driver, urn: str):
    """Create or find a Resource node in Neo4j."""

    with driver.session() as session:
        session.run(
            """
            MERGE (r:Resource {urn: $urn})
            """,
            urn=urn,
        )