from neo4j import GraphDatabase
from config import NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD

class GraphStore:
    def __init__(self):
        self.driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))

    def close(self):
        self.driver.close()

    def add_entity(self, name, etype):
        with self.driver.session() as session:
            session.run("MERGE (e:Entity {name: $name, type: $etype})", name=name, etype=etype)

    def add_relationship(self, ent1, ent2, rel_type):
        with self.driver.session() as session:
            session.run("""
            MATCH (a:Entity {name: $ent1}), (b:Entity {name: $ent2})
            MERGE (a)-[:RELATION {type: $rel_type}]->(b)
            """, ent1=ent1, ent2=ent2, rel_type=rel_type)

    def entity_exists(self, entity_name):
        with self.driver.session() as session:
            result = session.run(
                "MATCH (e:Entity {name: $name}) RETURN e LIMIT 1", name=entity_name
            )
            return result.single() is not None

    def query_related(self, entity_name, hops=1):
        # Only query if the entity exists
        if not self.entity_exists(entity_name):
            return []
        with self.driver.session() as session:
            result = session.run(f"""
            MATCH (e:Entity {{name: $name}})-[*1..{hops}]-(related)
            RETURN DISTINCT related.name AS name
            """, name=entity_name)
            return [r["name"] for r in result]
