from sqlalchemy import Column, Integer, String, ForeignKey, Date
from sqlalchemy.orm import relationship
from src.database import Base

class ProductionLine(Base):
    """Таблиця ліній виробництва"""
    __tablename__ = "production_lines"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)

    molds = relationship("Mold", back_populates="line")


class Material(Base):
    """Таблиця матеріалів"""
    __tablename__ = "materials"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)

    molds = relationship("Mold", back_populates="material")


class Mold(Base):
    """Таблиця форм"""
    __tablename__ = "molds"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    line_id = Column(Integer, ForeignKey("production_lines.id"), nullable=False)
    material_id = Column(Integer, ForeignKey("materials.id"), nullable=False)
    capacity = Column(Integer, nullable=False)

    line = relationship("ProductionLine", back_populates="molds")
    material = relationship("Material", back_populates="molds")
    orders = relationship("Order", back_populates="mold")


class Order(Base):
    """Таблиця замовлень"""
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    customer = Column(String, nullable=False)
    mold_id = Column(Integer, ForeignKey("molds.id"), nullable=False)
    quantity = Column(Integer, nullable=False)
    order_date = Column(Date, nullable=False)
    deadline = Column(Date, nullable=False)

    mold = relationship("Mold", back_populates="orders")
