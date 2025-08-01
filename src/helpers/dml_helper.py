from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert


class DmlHelper(object):

    @staticmethod
    def find_one(engine, model):
        model_cls = model.__class__
        model_data = model.model_dump()
        if model.unique_keys is None or len(model.unique_keys) == 0:
            raise Exception("The model does not have unique keys")
        with engine.connect() as conn:
            stmt = select(model_cls)
            for k in model.unique_keys:
                stmt = stmt.where(getattr(model_cls, k) == model_data[k])
            row = conn.execute(stmt).mappings().first()
            return dict(row) if row is not None else None

    @staticmethod
    def upsert(engine, model):
        if not model.unique_keys:
            raise ValueError("No upsert index elements specified for the model.")
        to_update = model.model_dump()
        if 'id' in to_update:
            del to_update['id']
        stmt = insert(model.__class__).values(to_update)
        statement = stmt.on_conflict_do_update(
            index_elements=model.unique_keys,
            set_=to_update,
        )
        with engine.connect() as conn:
            conn.execute(statement)
            conn.commit()
