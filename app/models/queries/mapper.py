
from app.models.queries.model import Query
from app.models.queries.shemas import QueryResponse


class QueryMapper:

    @staticmethod
    def to_response(query: Query) -> QueryResponse:
        return QueryResponse(
            id=query.id,
            user_id=query.user_id,
            question=query.question,
            answer=query.answer,
            sources=query.sources,
            created_at=query.created_at
        )

    @staticmethod
    def to_response_list(
        queries: list[Query]
    ) -> list[QueryResponse]:

        return [
            QueryMapper.to_response(query)
            for query in queries
        ]
