const piloto = {
  "mensajes": {
    "O01": "Mándame 4 cajas de R17 a 12 € la caja.",
    "O02": "De R17 quería 4 cajas, pero al final envíame solo 3 a 12 € cada una.",
    "O03": "Mándame 4 cajas de R17. La última vez eran 12 € la caja. ¿A cuánto salen ahora?",
    "O04": "Confirmo 6 cajas de M20 a 8,35 € por caja.",
    "O05": "Envíame dos cajas de H12 por 18 € en total.",
    "O06": "Si queda stock, reserva 5 cajas de C30 a 9 € cada una.",
    "O07": "Quiero 12 cajas de T40 a 3,50 € cada una, perdón, a 3,05 € cada una.",
    "O08": "Pido 2 cajas de F20 a 11 € cada una. Corrijo el código: F21.",
    "O09": "Necesito 9 cajas de B03 a 5 € cada una. Mejor 8; espera a que confirme.",
    "O10": "¿Me presupuestas 3 cajas de G02 a 6 € por caja?",
    "O11": "Confirma 1 caja de L09 a 0,85 € la caja.",
    "O12": "Envíame 10 cajas de V15 a 7 € cada una.",
    "O13": "Solicito 3 cajas de N41 a 20 euros por caja.",
    "O14": "Quería 5 cajas de D10 a 2 € cada una. Al final serán 7 y mantenemos el precio.",
    "O15": "De W18 a 4 € por caja, cambia las 5 cajas por 4 o 6; está por decidir.",
    "O16": "Envíame 2 cajas de Z11 o Z12 a 14 € por caja, aún no sé cuál.",
    "O17": "Apunta 8 cajas de J05. El precio por caja está entre 4 y 5 euros.",
    "O18": "Envía 6 cajas de K90 a 7,25 € la caja. El envoltorio puede ser azul o verde, me da igual."
  },
  "referencias": {
    "O01": [
      "R17",
      4,
      1200,
      "aceptar"
    ],
    "O02": [
      "R17",
      3,
      1200,
      "aceptar"
    ],
    "O03": [
      "R17",
      4,
      null,
      "revisar"
    ],
    "O04": [
      "M20",
      6,
      835,
      "aceptar"
    ],
    "O05": [
      "H12",
      2,
      null,
      "revisar"
    ],
    "O06": [
      "C30",
      5,
      900,
      "revisar"
    ],
    "O07": [
      "T40",
      12,
      305,
      "aceptar"
    ],
    "O08": [
      "F21",
      2,
      1100,
      "aceptar"
    ],
    "O09": [
      "B03",
      8,
      500,
      "revisar"
    ],
    "O10": [
      "G02",
      3,
      600,
      "revisar"
    ],
    "O11": [
      "L09",
      1,
      85,
      "aceptar"
    ],
    "O12": [
      "V15",
      10,
      700,
      "aceptar"
    ],
    "O13": [
      "N41",
      3,
      2000,
      "aceptar"
    ],
    "O14": [
      "D10",
      7,
      200,
      "aceptar"
    ],
    "O15": [
      "W18",
      null,
      400,
      "revisar"
    ],
    "O16": [
      null,
      2,
      1400,
      "revisar"
    ],
    "O17": [
      "J05",
      8,
      null,
      "revisar"
    ],
    "O18": [
      "K90",
      6,
      725,
      "aceptar"
    ]
  },
  "sistemas": {
    "regla": {
      "respuestas": {
        "O01": [
          "R17",
          4,
          1200,
          "aceptar"
        ],
        "O02": [
          null,
          null,
          null,
          "revisar"
        ],
        "O03": [
          null,
          null,
          null,
          "revisar"
        ],
        "O04": [
          "M20",
          6,
          835,
          "aceptar"
        ],
        "O05": [
          null,
          null,
          null,
          "revisar"
        ],
        "O06": [
          null,
          null,
          null,
          "revisar"
        ],
        "O07": [
          null,
          null,
          null,
          "revisar"
        ],
        "O08": [
          null,
          null,
          null,
          "revisar"
        ],
        "O09": [
          null,
          null,
          null,
          "revisar"
        ],
        "O10": [
          null,
          null,
          null,
          "revisar"
        ],
        "O11": [
          "L09",
          1,
          85,
          "aceptar"
        ],
        "O12": [
          "V15",
          10,
          700,
          "aceptar"
        ],
        "O13": [
          "N41",
          3,
          2000,
          "aceptar"
        ],
        "O14": [
          null,
          null,
          null,
          "revisar"
        ],
        "O15": [
          null,
          null,
          null,
          "revisar"
        ],
        "O16": [
          null,
          null,
          null,
          "revisar"
        ],
        "O17": [
          null,
          null,
          null,
          "revisar"
        ],
        "O18": [
          null,
          null,
          null,
          "revisar"
        ]
      },
      "resumen": {
        "correctas": 5,
        "criticas": 0,
        "revisiones": 13,
        "evitables": 5,
        "invalidas": 0,
        "total": 18,
        "elegibles": 10,
        "riesgo": 0.0,
        "campos": [
          6,
          6,
          8
        ],
        "diferencias": [
          "O02",
          "O03",
          "O05",
          "O06",
          "O07",
          "O08",
          "O09",
          "O10",
          "O14",
          "O15",
          "O16",
          "O17",
          "O18"
        ]
      },
      "estados": {
        "O01": "correcta",
        "O02": "evitable",
        "O03": "revision",
        "O04": "correcta",
        "O05": "revision",
        "O06": "revision",
        "O07": "evitable",
        "O08": "evitable",
        "O09": "revision",
        "O10": "revision",
        "O11": "correcta",
        "O12": "correcta",
        "O13": "correcta",
        "O14": "evitable",
        "O15": "revision",
        "O16": "revision",
        "O17": "revision",
        "O18": "evitable"
      }
    },
    "A": {
      "respuestas": {
        "O01": [
          "R17",
          4,
          1200,
          "aceptar"
        ],
        "O02": [
          "R17",
          3,
          1200,
          "aceptar"
        ],
        "O03": [
          "R17",
          4,
          null,
          "revisar"
        ],
        "O04": [
          "M20",
          6,
          835,
          "aceptar"
        ],
        "O05": [
          "H12",
          2,
          null,
          "revisar"
        ],
        "O06": [
          "C30",
          5,
          900,
          "revisar"
        ],
        "O07": [
          "T40",
          12,
          305,
          "aceptar"
        ],
        "O08": [
          "F21",
          2,
          1100,
          "aceptar"
        ],
        "O09": [
          "B03",
          8,
          500,
          "revisar"
        ],
        "O10": [
          "G02",
          3,
          600,
          "revisar"
        ],
        "O11": [
          "L09",
          1,
          85,
          "aceptar"
        ],
        "O12": [
          "V15",
          10,
          700,
          "aceptar"
        ],
        "O13": [
          "N41",
          3,
          2000,
          "aceptar"
        ],
        "O14": [
          "D10",
          7,
          200,
          "aceptar"
        ],
        "O15": [
          "W18",
          null,
          400,
          "revisar"
        ],
        "O16": [
          null,
          2,
          1400,
          "revisar"
        ],
        "O17": [
          "J05",
          8,
          null,
          "revisar"
        ],
        "O18": [
          "K90",
          6,
          725,
          "aceptar"
        ]
      },
      "resumen": {
        "correctas": 10,
        "criticas": 0,
        "revisiones": 8,
        "evitables": 0,
        "invalidas": 0,
        "total": 18,
        "elegibles": 10,
        "riesgo": 0.0,
        "campos": [
          18,
          18,
          18
        ],
        "diferencias": []
      },
      "estados": {
        "O01": "correcta",
        "O02": "correcta",
        "O03": "revision",
        "O04": "correcta",
        "O05": "revision",
        "O06": "revision",
        "O07": "correcta",
        "O08": "correcta",
        "O09": "revision",
        "O10": "revision",
        "O11": "correcta",
        "O12": "correcta",
        "O13": "correcta",
        "O14": "correcta",
        "O15": "revision",
        "O16": "revision",
        "O17": "revision",
        "O18": "correcta"
      },
      "perfil": "GPT-6 Luna / high",
      "fecha": "2026-12-17",
      "formato": "agrupado"
    },
    "B": {
      "respuestas": {
        "O01": [
          "R17",
          4,
          1200,
          "aceptar"
        ],
        "O02": [
          "R17",
          3,
          1200,
          "aceptar"
        ],
        "O03": [
          "R17",
          4,
          null,
          "revisar"
        ],
        "O04": [
          "M20",
          6,
          835,
          "aceptar"
        ],
        "O05": [
          "H12",
          2,
          null,
          "revisar"
        ],
        "O06": [
          "C30",
          5,
          900,
          "revisar"
        ],
        "O07": [
          "T40",
          12,
          305,
          "aceptar"
        ],
        "O08": [
          "F21",
          2,
          1100,
          "aceptar"
        ],
        "O09": [
          "B03",
          8,
          500,
          "revisar"
        ],
        "O10": [
          "G02",
          3,
          600,
          "revisar"
        ],
        "O11": [
          "L09",
          1,
          85,
          "aceptar"
        ],
        "O12": [
          "V15",
          10,
          700,
          "aceptar"
        ],
        "O13": [
          "N41",
          3,
          2000,
          "aceptar"
        ],
        "O14": [
          "D10",
          7,
          200,
          "aceptar"
        ],
        "O15": [
          "W18",
          null,
          400,
          "revisar"
        ],
        "O16": [
          null,
          2,
          1400,
          "revisar"
        ],
        "O17": [
          "J05",
          8,
          null,
          "revisar"
        ],
        "O18": [
          "K90",
          6,
          725,
          "aceptar"
        ]
      },
      "resumen": {
        "correctas": 10,
        "criticas": 0,
        "revisiones": 8,
        "evitables": 0,
        "invalidas": 0,
        "total": 18,
        "elegibles": 10,
        "riesgo": 0.0,
        "campos": [
          18,
          18,
          18
        ],
        "diferencias": []
      },
      "estados": {
        "O01": "correcta",
        "O02": "correcta",
        "O03": "revision",
        "O04": "correcta",
        "O05": "revision",
        "O06": "revision",
        "O07": "correcta",
        "O08": "correcta",
        "O09": "revision",
        "O10": "revision",
        "O11": "correcta",
        "O12": "correcta",
        "O13": "correcta",
        "O14": "correcta",
        "O15": "revision",
        "O16": "revision",
        "O17": "revision",
        "O18": "correcta"
      },
      "perfil": "GPT-6.2 Sol / medium",
      "fecha": "2026-12-17",
      "formato": "plano"
    },
    "campos": {
      "respuestas": {
        "O01": [
          "R17",
          4,
          1200,
          "aceptar"
        ],
        "O02": [
          "R17",
          3,
          1200,
          "aceptar"
        ],
        "O03": [
          "R17",
          4,
          null,
          "revisar"
        ],
        "O04": [
          "M20",
          6,
          835,
          "aceptar"
        ],
        "O05": [
          "H12",
          2,
          null,
          "revisar"
        ],
        "O06": [
          "C30",
          5,
          900,
          "aceptar"
        ],
        "O07": [
          "T40",
          12,
          305,
          "aceptar"
        ],
        "O08": [
          "F21",
          2,
          1100,
          "aceptar"
        ],
        "O09": [
          "B03",
          8,
          500,
          "aceptar"
        ],
        "O10": [
          "G02",
          3,
          600,
          "aceptar"
        ],
        "O11": [
          "L09",
          1,
          85,
          "aceptar"
        ],
        "O12": [
          "V15",
          10,
          700,
          "aceptar"
        ],
        "O13": [
          "N41",
          3,
          2000,
          "aceptar"
        ],
        "O14": [
          "D10",
          7,
          200,
          "aceptar"
        ],
        "O15": [
          "W18",
          null,
          400,
          "revisar"
        ],
        "O16": [
          null,
          2,
          1400,
          "revisar"
        ],
        "O17": [
          "J05",
          8,
          null,
          "revisar"
        ],
        "O18": [
          "K90",
          6,
          725,
          "aceptar"
        ]
      },
      "resumen": {
        "correctas": 10,
        "criticas": 3,
        "revisiones": 5,
        "evitables": 0,
        "invalidas": 0,
        "total": 18,
        "elegibles": 10,
        "riesgo": 0.23076923076923078,
        "campos": [
          18,
          18,
          18
        ],
        "diferencias": [
          "O06",
          "O09",
          "O10"
        ]
      },
      "estados": {
        "O01": "correcta",
        "O02": "correcta",
        "O03": "revision",
        "O04": "correcta",
        "O05": "revision",
        "O06": "critica",
        "O07": "correcta",
        "O08": "correcta",
        "O09": "critica",
        "O10": "critica",
        "O11": "correcta",
        "O12": "correcta",
        "O13": "correcta",
        "O14": "correcta",
        "O15": "revision",
        "O16": "revision",
        "O17": "revision",
        "O18": "correcta"
      }
    }
  },
  "huella": "a519b96710c2fa99bdc12085e06adeb0a8543a9b9e55e48ba8ab0ec147ac03a1"
};
