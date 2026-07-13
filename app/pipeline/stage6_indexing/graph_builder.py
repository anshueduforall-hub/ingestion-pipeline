from app.db.models.relationship import ChunkRelationship
from app.db.repositories.relationship_repo import RelationshipRepo
from app.models.schemas import LinkType


class GraphBuilder:
    def __init__(self, rel_repo: RelationshipRepo):
        self.rel_repo = rel_repo

    async def add_edge(self, source_id, target_id, link_type: LinkType) -> ChunkRelationship:
        rel = ChunkRelationship(
            source_chunk_id=source_id,
            target_chunk_id=target_id,
            link_type=link_type,
        )
        return await self.rel_repo.create(rel)
