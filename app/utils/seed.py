from datetime import datetime, timedelta
import random
from app import create_app, db
from app.models.user import User
from app.models.soldier import Soldier
from app.models.health_record import HealthRecord
from app.models.risk_assessment import RiskAssessment
from app.models.alert import Alert
from app.models.mission import Mission, MissionAssignment

app = create_app()


def seed():
    with app.app_context():
        db.drop_all()
        db.create_all()

        admin = User(username="admin", email="admin@battlecare.local", role="Admin")
        admin.set_password("AdminPass123")
        commander = User(username="commander", email="commander@battlecare.local", role="Commander")
        commander.set_password("CommanderPass123")
        medic = User(username="medic", email="medic@battlecare.local", role="Medical Officer")
        medic.set_password("MedicPass123")
        operator = User(username="operator", email="operator@battlecare.local", role="Operator")
        operator.set_password("OperatorPass123")

        db.session.add_all([admin, commander, medic, operator])
        db.session.commit()

        soldiers = []
        for i in range(1, 13):
            soldier = Soldier(
                soldier_id=f"CH-{i:03}",
                name=f"Soldier {i}",
                rank=random.choice(["Private", "Corporal", "Sergeant", "Lieutenant"]),
                battalion=random.choice(["Alpha", "Bravo", "Charlie"]),
                status=random.choice(["Active", "Standby", "Injured"]),
                last_update=datetime.utcnow() - timedelta(minutes=random.randint(0, 90)),
            )
            soldiers.append(soldier)
            db.session.add(soldier)

        db.session.commit()

        mission = Mission(
            name="Operation Nightfall",
            status="Active",
            health_readiness=82.3,
            mission_risk_score=46.7,
            progress=76,
            leader_id=soldiers[0].id,
        )
        mission.assigned_soldiers = soldiers[:6]
        db.session.add(mission)
        db.session.commit()

        for soldier in soldiers:
            for offset in range(6):
                record = HealthRecord(
                    soldier_id=soldier.id,
                    heart_rate=random.randint(55, 115),
                    temperature=round(random.uniform(36.2, 39.4), 1),
                    stress_level=random.randint(20, 95),
                    fatigue_level=random.randint(15, 90),
                    risk_score=round(random.uniform(15.0, 92.0), 1),
                    recorded_at=datetime.utcnow() - timedelta(hours=offset * 3),
                )
                db.session.add(record)
            db.session.commit()
            latest = soldier.health_records.order_by(HealthRecord.recorded_at.desc()).first()
            category = "SAFE"
            if latest.risk_score >= 80:
                category = "CRITICAL"
            elif latest.risk_score >= 60:
                category = "HIGH RISK"
            elif latest.risk_score >= 35:
                category = "WARNING"
            recommendation = f"Follow standard mission readiness and health protocols for {category}."
            assessment = RiskAssessment(
                soldier_id=soldier.id,
                category=category,
                risk_score=latest.risk_score,
                recommendation=recommendation,
                assessed_at=latest.recorded_at,
            )
            db.session.add(assessment)
        db.session.commit()

        for soldier in soldiers[:4]:
            alert = Alert(
                soldier_id=soldier.id,
                alert_type=random.choice(["Medical Alert", "Stress Alert", "Fatigue Alert", "Emergency Alert"]),
                severity=random.choice(["Warning", "Critical"]),
                message="Health vector exceeded safe operational threshold.",
            )
            db.session.add(alert)
        db.session.commit()
        print("Database seeded with sample BattleCare data.")


if __name__ == "__main__":
    seed()
