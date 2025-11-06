from app.modules.products.domain.product_repo import ProductRepository
from app.modules.products.domain.product_entity import ProductEntity
from app.modules.products.infra.product_model import ProductTable
from app.core.logger.repo import LoggerRepository

from app.modules.products.infra.mappers.entity_to_table_mapper import ModelToEntityMapper

from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select
from typing import List

class InfraProductRepository(ProductRepository):
    def __init__(
            self,
            db_session: AsyncSession,
            logger: LoggerRepository
            ):
        self.db_session: AsyncSession = db_session
        self.logger = logger

    async def save_product(self, product: ProductEntity) -> None:
        try:
            product_table = ModelToEntityMapper.to_model(product)
            self.db_session.add(product_table)
            await self.db_session.commit()
            await self.db_session.refresh(product_table)
            return product_table
        except Exception as e:
            await self.db_session.rollback()
            raise RuntimeError(f"Error al guardar el producto: {e}")
        
    async def search_similar_embedding(self, embedding_arg: List[float]) -> ProductEntity:
        try:
            self.logger.info(f"Iniciando búsqueda de producto similar. Embedding recibido: {embedding_arg[:5]}... (total {len(embedding_arg)} dims)")

            statement = (
                select(ProductTable)
                .order_by(ProductTable.embedding.op("<->")(embedding_arg))
                .limit(1)
            )

            self.logger.info(f"Statement generado para búsqueda de embedding: {statement}")

            result = await self.db_session.exec(statement)
            product_db = result.first()

            if not product_db:
                self.logger.info("No se encontró producto similar.")
                return None

            self.logger.info(f"Producto similar encontrado: id={product_db.id}, title={product_db.title}")
            return ModelToEntityMapper.to_entity(product_db)

        except Exception as e:
            self.logger.error(f"Error al buscar producto similar: {e}")
            raise RuntimeError(f"Error al buscar producto similar: {e}")

    async def get_by_id(self, product_id: int):
        try:
            product_db = await self.db_session.get(ProductTable, product_id)
            if not product_db:
                return None
            return ModelToEntityMapper.to_entity(product_db)
        except Exception as e:
            raise RuntimeError(f"Error al obtener producto por ID: {str(e)}")