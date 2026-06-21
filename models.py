from sqlalchemy import Column, Integer, String, ForeignKey, Date
from sqlalchemy.orm import relationship
from db import Base

class Group(Base):
    __tablename__ = 'groups'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False, unique=True)
    
    students = relationship('Student', back_populates='group', cascade='all, delete-orphan')

class Student(Base):
    __tablename__ = 'students'
    
    id = Column(Integer, primary_key=True)
    fullname = Column(String(150), nullable=False)
    group_id = Column(Integer, ForeignKey('groups.id', ondelete='CASCADE'), nullable=False)
    
    group = relationship('Group', back_populates='students')
    grades = relationship('Grade', back_populates='student', cascade='all, delete-orphan')

class Teacher(Base):
    __tablename__ = 'teachers'
    
    id = Column(Integer, primary_key=True)
    fullname = Column(String(150), nullable=False)
    
    subjects = relationship('Subject', back_populates='teacher', cascade='all, delete-orphan')

class Subject(Base):
    __tablename__ = 'subjects'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False, unique=True)
    teacher_id = Column(Integer, ForeignKey('teachers.id', ondelete='CASCADE'), nullable=False)
    
    teacher = relationship('Teacher', back_populates='subjects')
    grades = relationship('Grade', back_populates='subject', cascade='all, delete-orphan')

class Grade(Base):
    __tablename__ = 'grades'
    
    id = Column(Integer, primary_key=True)
    grade = Column(Integer, nullable=False)
    date_received = Column(Date, nullable=False)
    student_id = Column(Integer, ForeignKey('students.id', ondelete='CASCADE'), nullable=False)
    subject_id = Column(Integer, ForeignKey('subjects.id', ondelete='CASCADE'), nullable=False)
    
    student = relationship('Student', back_populates='grades')
    subject = relationship('Subject', back_populates='grades')