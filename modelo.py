
from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

def crear_cpd(variable, covid_si, dengue_si):

    return TabularCPD(
        variable=variable,
        variable_card=2,
        values=[
            [1 - covid_si, 1 - dengue_si],
            [covid_si, dengue_si]
        ],
        evidence=["Enfermedad"],
        evidence_card=[2],
        state_names={
            variable: ["No", "Si"],
            "Enfermedad": ["COVID", "DENGUE"]
        }
    )

def crear_modelo():

    sintomas = [
        "Fiebre",
        "Tos",
        "DolorGarganta",
        "DolorMuscular",
        "PerdidaOlfato",
        "DificultadRespiratoria",
        "DolorOjos",
        "Diarrea",
        "Nauseas",
        "DolorArticular",
        "SangradoNasal",
        "PicadurasMosquito",
        "ContactoInfectados",
        "ViajesRecientes",
        "VacunacionCOVID"
    ]

    modelo = DiscreteBayesianNetwork([
        ("Enfermedad", s) for s in sintomas
    ])

    cpd_enfermedad = TabularCPD(
        variable="Enfermedad",
        variable_card=2,
        values=[[0.5], [0.5]],
        state_names={
            "Enfermedad": ["COVID", "DENGUE"]
        }
    )

    cpds = [

        crear_cpd("Fiebre", 0.80, 0.90),
        crear_cpd("Tos", 0.75, 0.20),
        crear_cpd("DolorGarganta", 0.70, 0.30),
        crear_cpd("DolorMuscular", 0.70, 0.90),
        crear_cpd("PerdidaOlfato", 0.85, 0.05),

        crear_cpd("DificultadRespiratoria", 0.70, 0.20),
        crear_cpd("DolorOjos", 0.20, 0.80),
        crear_cpd("Diarrea", 0.40, 0.30),
        crear_cpd("Nauseas", 0.30, 0.70),
        crear_cpd("DolorArticular", 0.30, 0.80),
        crear_cpd("SangradoNasal", 0.05, 0.85),

        crear_cpd("PicadurasMosquito", 0.05, 0.85),
        crear_cpd("ContactoInfectados", 0.85, 0.30),
        crear_cpd("ViajesRecientes", 0.50, 0.60),

        # Vacunado reduce COVID
        crear_cpd("VacunacionCOVID", 0.30, 0.70),
    ]

    modelo.add_cpds(cpd_enfermedad, *cpds)

    inferencia = VariableElimination(modelo)

    return modelo, inferencia