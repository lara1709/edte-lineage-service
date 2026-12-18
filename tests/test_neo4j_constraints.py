from unittest.mock import MagicMock, Mock
from app.neo4j_client import ensure_constraints


def test_ensure_constraints_creates_unique_resource_urn():
    driver = Mock()
    session = MagicMock()
    driver.session = MagicMock()
    driver.session.return_value.__enter__.return_value = session

    ensure_constraints(driver)

    query = session.run.call_args.args[0]
    assert "unique_resource_urn" in query
    assert "IF NOT EXISTS" in query
    assert "(r:Resource)" in query
    assert "r.urn IS UNIQUE" in query
