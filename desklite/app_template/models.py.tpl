from desklite.core.database import db


class {{ AppClass }}(db.Model):
    __tablename__ = '{{ app_name }}'
    id = db.Column(db.Integer, primary_key=True)