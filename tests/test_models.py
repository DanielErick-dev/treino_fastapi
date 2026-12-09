from sqlalchemy import select

from app.models import Mission


def test_create_mission(session):
    new_mission = Mission(title='Missão Nova 01', reward=4.5, difficulty=2)
    session.add(new_mission)
    session.commit()

    mission = session.scalar(select(Mission).where(Mission.title == 'Missão Nova 01'))
    assert mission.title == 'Missão Nova 01'