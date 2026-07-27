from typing import Generic, Type, TypeVar

from sqlalchemy.orm import Session

ModelType = TypeVar("ModelType")


class BaseRepository(Generic[ModelType]):
    """
    Generic repository providing common CRUD operations.
    """

    def __init__(
        self,
        db: Session,
        model: Type[ModelType],
    ):
        self.db = db
        self.model = model

    # -----------------------------------------------------

    def create(self, obj: ModelType) -> ModelType:

        self.db.add(obj)

        self.db.commit()

        self.db.refresh(obj)

        return obj

    # -----------------------------------------------------

    # -----------------------------------------------------


    def update(self, obj: ModelType) -> ModelType:
        """
        Update an existing object.
        """

        self.db.commit()

        self.db.refresh(obj)

        return obj

    def get_by_id(self, obj_id: int):

        return self.db.query(self.model).filter(self.model.id == obj_id).first()

    # -----------------------------------------------------

    def get_all(self):

        return self.db.query(self.model).all()

    # -----------------------------------------------------

    def delete(self, obj_id: int):

        obj = self.get_by_id(obj_id)

        if obj is None:
            return False

        self.db.delete(obj)

        self.db.commit()

        return True

    # -----------------------------------------------------

    def count(self):

        return self.db.query(self.model).count()
