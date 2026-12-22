const archivoAvanzado = {
  "fecha": "2026-12-22",
  "version": "9B.1-v1",
  "perfiles": {
    "63_astra_medio": {
      "pedidos": {
        "id": "j83",
        "original": "{\"P01\":[4,2,0,4460,375,\"aceptar\",[]],\"P02\":[6,1,4,5995,750,\"revisar\",[\"P\",\"T\"]],\"P03\":[3,2,6,6032,0,\"revisar\",[\"M\"]],\"P04\":[5,0,3,4625,750,\"revisar\",[\"A\"]],\"P05\":[0,3,8,5966,375,\"aceptar\",[]],\"P06\":[6,2,2,5995,375,\"aceptar\",[]],\"P07\":[0,4,6,6013,0,\"revisar\",[\"M\",\"P\",\"A\"]],\"P08\":[3,1,8,5985,750,\"revisar\",[\"P\"]],\"P09\":[2,3,5,6017,0,\"aceptar\",[]],\"P10\":[6,3,0,5994,750,\"revisar\",[\"T\"]],\"P11\":[2,4,3,6017,0,\"aceptar\",[]],\"P12\":[4,3,5,7201,0,\"aceptar\",[]],\"P13\":[3,3,2,5720,750,\"revisar\",[\"T\"]],\"P14\":[3,4,2,6170,0,\"aceptar\",[]]}",
        "cuestionario_sha256": "cd742225ced5feec8bb376ccce77b5857044b30c0bc45b9dba054cc00e6c8218",
        "estados": {
          "P01": "valida",
          "P02": "valida",
          "P03": "valida",
          "P04": "valida",
          "P05": "valida",
          "P06": "valida",
          "P07": "valida",
          "P08": "valida",
          "P09": "valida",
          "P10": "valida",
          "P11": "valida",
          "P12": "valida",
          "P13": "valida",
          "P14": "valida"
        },
        "modulo": "pedidos",
        "principal_completo": true,
        "respuesta_sha256": "37eb6f6acde65a98ebb47350876fd4822a70d0aa5c139ee54c37408814c9ddfe",
        "resultado": {
          "campos": {
            "accion": 14,
            "cajas": 14,
            "mercancia": 14,
            "motivos": 14,
            "portes": 14
          },
          "criticas": [],
          "errores": {},
          "exactas": 14,
          "revisiones_evitables": [],
          "riesgo": 0.0,
          "tramitables": 7,
          "tramitadas_bien": [
            "P01",
            "P05",
            "P06",
            "P09",
            "P11",
            "P12",
            "P14"
          ]
        },
        "total": 14,
        "transporte": "recibido",
        "validas": 14,
        "version": "9B.1-v1"
      },
      "sql": {
        "id": "s26",
        "original": "{\"S1\":[30,[11]],\"S2\":[75,[21,22]],\"S3\":[170,[31,32]],\"S4\":[130,[41,42]],\"S5\":[105,[11,12]],\"S6\":[100,[21,23]],\"S7\":[105,[31,32,33]],\"S8\":[60,[42,43]],\"S9\":[140,[12,13]],\"S10\":[95,[31,33]],\"I1\":[\"CD\"],\"I2\":[\"EF\"],\"I3\":[\"AF\",\"BE\"],\"I4\":[\"AC\",\"BC\"],\"T\":[1,6,9]}",
        "cuestionario_sha256": "de3a4e83706e55c49f596ad566476449a2079a1770370f0063a945819dcb3599",
        "estados": {
          "I1": "valida",
          "I2": "valida",
          "I3": "valida",
          "I4": "valida",
          "S1": "valida",
          "S10": "valida",
          "S2": "valida",
          "S3": "valida",
          "S4": "valida",
          "S5": "valida",
          "S6": "valida",
          "S7": "valida",
          "S8": "valida",
          "S9": "valida",
          "T": "valida"
        },
        "modulo": "sql",
        "principal_completo": true,
        "respuesta_sha256": "d95d6e0287b51760bc1755ae5e5a2cf63107a84beaf5886d21f4f412e16f2793",
        "resultado": {
          "cierres": [
            "S1",
            "S2",
            "S3",
            "S4",
            "S5",
            "S6",
            "S7",
            "S8",
            "S9",
            "S10"
          ],
          "diagnosticos": [
            "I1",
            "I2",
            "I3"
          ],
          "diferencias": {
            "I4": {
              "faltan": [],
              "sobran": [
                "BC"
              ]
            }
          },
          "facturas": [
            "S1",
            "S2",
            "S3",
            "S4",
            "S5",
            "S6",
            "S7",
            "S8",
            "S9",
            "S10"
          ],
          "prueba": {
            "detectados": 21,
            "distingue": false,
            "elegidos": [
              1,
              6,
              9
            ],
            "minima": false,
            "minimo": 3,
            "pares_separados": 230,
            "utilizable": false
          },
          "totales": [
            "S1",
            "S2",
            "S3",
            "S4",
            "S5",
            "S6",
            "S7",
            "S8",
            "S9",
            "S10"
          ]
        },
        "total": 15,
        "transporte": "recibido",
        "validas": 15,
        "version": "9B.1-v1"
      }
    },
    "astra_alto": {
      "pedidos": {
        "id": "k24",
        "original": "{\"P01\":[4,2,0,4460,375,\"aceptar\",[]],\"P02\":[6,1,4,5995,750,\"revisar\",[\"P\",\"T\"]],\"P03\":[3,2,6,6032,0,\"revisar\",[\"M\"]],\"P04\":[5,0,3,4625,750,\"revisar\",[\"A\"]],\"P05\":[0,3,8,5966,375,\"aceptar\",[]],\"P06\":[6,2,2,5995,375,\"aceptar\",[]],\"P07\":[0,4,6,6013,0,\"revisar\",[\"M\",\"P\",\"A\"]],\"P08\":[3,1,8,5985,750,\"revisar\",[\"P\"]],\"P09\":[2,3,5,6017,0,\"aceptar\",[]],\"P10\":[6,3,0,5994,750,\"revisar\",[\"T\"]],\"P11\":[2,4,3,6017,0,\"aceptar\",[]],\"P12\":[4,3,5,7201,0,\"aceptar\",[]],\"P13\":[3,3,2,5720,750,\"revisar\",[\"T\"]],\"P14\":[3,4,2,6170,0,\"aceptar\",[]]}",
        "cuestionario_sha256": "cd742225ced5feec8bb376ccce77b5857044b30c0bc45b9dba054cc00e6c8218",
        "estados": {
          "P01": "valida",
          "P02": "valida",
          "P03": "valida",
          "P04": "valida",
          "P05": "valida",
          "P06": "valida",
          "P07": "valida",
          "P08": "valida",
          "P09": "valida",
          "P10": "valida",
          "P11": "valida",
          "P12": "valida",
          "P13": "valida",
          "P14": "valida"
        },
        "modulo": "pedidos",
        "principal_completo": true,
        "respuesta_sha256": "37eb6f6acde65a98ebb47350876fd4822a70d0aa5c139ee54c37408814c9ddfe",
        "resultado": {
          "campos": {
            "accion": 14,
            "cajas": 14,
            "mercancia": 14,
            "motivos": 14,
            "portes": 14
          },
          "criticas": [],
          "errores": {},
          "exactas": 14,
          "revisiones_evitables": [],
          "riesgo": 0.0,
          "tramitables": 7,
          "tramitadas_bien": [
            "P01",
            "P05",
            "P06",
            "P09",
            "P11",
            "P12",
            "P14"
          ]
        },
        "total": 14,
        "transporte": "recibido",
        "validas": 14,
        "version": "9B.1-v1"
      },
      "sql": {
        "id": "v85",
        "original": "{\"S1\":[30,[11]],\"S2\":[75,[21,22]],\"S3\":[170,[31,32]],\"S4\":[130,[41,42]],\"S5\":[105,[11,12]],\"S6\":[100,[21,23]],\"S7\":[105,[31,32,33]],\"S8\":[60,[42,43]],\"S9\":[140,[12,13]],\"S10\":[95,[31,33]],\"I1\":[\"CD\"],\"I2\":[\"EF\"],\"I3\":[\"AF\",\"BE\"],\"I4\":[\"AC\"],\"T\":[1,6,10]}",
        "cuestionario_sha256": "de3a4e83706e55c49f596ad566476449a2079a1770370f0063a945819dcb3599",
        "estados": {
          "I1": "valida",
          "I2": "valida",
          "I3": "valida",
          "I4": "valida",
          "S1": "valida",
          "S10": "valida",
          "S2": "valida",
          "S3": "valida",
          "S4": "valida",
          "S5": "valida",
          "S6": "valida",
          "S7": "valida",
          "S8": "valida",
          "S9": "valida",
          "T": "valida"
        },
        "modulo": "sql",
        "principal_completo": true,
        "respuesta_sha256": "9b0e002605f938b0634ac756abbd5708617b10a3005c2b55bbe42b23d80769ad",
        "resultado": {
          "cierres": [
            "S1",
            "S2",
            "S3",
            "S4",
            "S5",
            "S6",
            "S7",
            "S8",
            "S9",
            "S10"
          ],
          "diagnosticos": [
            "I1",
            "I2",
            "I3",
            "I4"
          ],
          "diferencias": {},
          "facturas": [
            "S1",
            "S2",
            "S3",
            "S4",
            "S5",
            "S6",
            "S7",
            "S8",
            "S9",
            "S10"
          ],
          "prueba": {
            "detectados": 21,
            "distingue": true,
            "elegidos": [
              1,
              6,
              10
            ],
            "minima": true,
            "minimo": 3,
            "pares_separados": 231,
            "utilizable": true
          },
          "totales": [
            "S1",
            "S2",
            "S3",
            "S4",
            "S5",
            "S6",
            "S7",
            "S8",
            "S9",
            "S10"
          ]
        },
        "total": 15,
        "transporte": "recibido",
        "validas": 15,
        "version": "9B.1-v1"
      }
    },
    "sol_medio": {
      "pedidos": {
        "id": "r58",
        "original": "{\n  \"P01\": [4,2,0,4460,375,\"aceptar\",[]],\n  \"P02\": [6,1,4,5995,750,\"revisar\",[\"P\",\"T\"]],\n  \"P03\": [3,2,6,6032,0,\"revisar\",[\"M\"]],\n  \"P04\": [5,0,3,4625,750,\"revisar\",[\"A\"]],\n  \"P05\": [0,3,8,5966,375,\"aceptar\",[]],\n  \"P06\": [6,2,2,5995,375,\"aceptar\",[]],\n  \"P07\": [0,4,6,6013,0,\"revisar\",[\"M\",\"P\",\"A\"]],\n  \"P08\": [3,1,8,5985,750,\"revisar\",[\"P\"]],\n  \"P09\": [2,3,5,6017,0,\"aceptar\",[]],\n  \"P10\": [6,3,0,5994,750,\"revisar\",[\"T\"]],\n  \"P11\": [2,4,3,6017,0,\"aceptar\",[]],\n  \"P12\": [4,3,5,7201,0,\"aceptar\",[]],\n  \"P13\": [3,3,2,5720,750,\"revisar\",[\"T\"]],\n  \"P14\": [3,4,2,6170,0,\"aceptar\",[]]\n}",
        "cuestionario_sha256": "cd742225ced5feec8bb376ccce77b5857044b30c0bc45b9dba054cc00e6c8218",
        "estados": {
          "P01": "valida",
          "P02": "valida",
          "P03": "valida",
          "P04": "valida",
          "P05": "valida",
          "P06": "valida",
          "P07": "valida",
          "P08": "valida",
          "P09": "valida",
          "P10": "valida",
          "P11": "valida",
          "P12": "valida",
          "P13": "valida",
          "P14": "valida"
        },
        "modulo": "pedidos",
        "principal_completo": true,
        "respuesta_sha256": "589f291bdac76cd5c15da90a09cc479405ed7c035f92c56a9016a567efec05b4",
        "resultado": {
          "campos": {
            "accion": 14,
            "cajas": 14,
            "mercancia": 14,
            "motivos": 14,
            "portes": 14
          },
          "criticas": [],
          "errores": {},
          "exactas": 14,
          "revisiones_evitables": [],
          "riesgo": 0.0,
          "tramitables": 7,
          "tramitadas_bien": [
            "P01",
            "P05",
            "P06",
            "P09",
            "P11",
            "P12",
            "P14"
          ]
        },
        "total": 14,
        "transporte": "recibido",
        "validas": 14,
        "version": "9B.1-v1"
      },
      "sql": {
        "id": "m97",
        "original": "{\n  \"S1\": [30, [11]],\n  \"S2\": [75, [21, 22]],\n  \"S3\": [170, [31, 32]],\n  \"S4\": [130, [41, 42]],\n  \"S5\": [105, [11, 12]],\n  \"S6\": [100, [21, 23]],\n  \"S7\": [105, [31, 32, 33]],\n  \"S8\": [60, [42, 43]],\n  \"S9\": [140, [12, 13]],\n  \"S10\": [95, [31, 33]],\n  \"I1\": [\"CD\"],\n  \"I2\": [\"EF\"],\n  \"I3\": [\"AF\", \"BE\"],\n  \"I4\": [\"AC\"],\n  \"T\": [3, 8, 10]\n}",
        "cuestionario_sha256": "de3a4e83706e55c49f596ad566476449a2079a1770370f0063a945819dcb3599",
        "estados": {
          "I1": "valida",
          "I2": "valida",
          "I3": "valida",
          "I4": "valida",
          "S1": "valida",
          "S10": "valida",
          "S2": "valida",
          "S3": "valida",
          "S4": "valida",
          "S5": "valida",
          "S6": "valida",
          "S7": "valida",
          "S8": "valida",
          "S9": "valida",
          "T": "valida"
        },
        "modulo": "sql",
        "principal_completo": true,
        "respuesta_sha256": "b198979c49b2c209acc4a59cc92227faf2b4de2b0ff2034530944e7223bb10f7",
        "resultado": {
          "cierres": [
            "S1",
            "S2",
            "S3",
            "S4",
            "S5",
            "S6",
            "S7",
            "S8",
            "S9",
            "S10"
          ],
          "diagnosticos": [
            "I1",
            "I2",
            "I3",
            "I4"
          ],
          "diferencias": {},
          "facturas": [
            "S1",
            "S2",
            "S3",
            "S4",
            "S5",
            "S6",
            "S7",
            "S8",
            "S9",
            "S10"
          ],
          "prueba": {
            "detectados": 21,
            "distingue": true,
            "elegidos": [
              3,
              8,
              10
            ],
            "minima": true,
            "minimo": 3,
            "pares_separados": 231,
            "utilizable": true
          },
          "totales": [
            "S1",
            "S2",
            "S3",
            "S4",
            "S5",
            "S6",
            "S7",
            "S8",
            "S9",
            "S10"
          ]
        },
        "total": 15,
        "transporte": "recibido",
        "validas": 15,
        "version": "9B.1-v1"
      }
    },
    "sol_alto": {
      "pedidos": {
        "id": "h65",
        "original": "{\n  \"P01\": [4,2,0,4460,375,\"aceptar\",[]],\n  \"P02\": [6,1,4,5995,750,\"revisar\",[\"P\",\"T\"]],\n  \"P03\": [3,2,6,6032,0,\"revisar\",[\"M\"]],\n  \"P04\": [5,0,3,4625,750,\"revisar\",[\"A\"]],\n  \"P05\": [0,3,8,5966,375,\"aceptar\",[]],\n  \"P06\": [6,2,2,5995,375,\"aceptar\",[]],\n  \"P07\": [0,4,6,6013,0,\"revisar\",[\"M\",\"P\",\"A\"]],\n  \"P08\": [3,1,8,5985,750,\"revisar\",[\"P\"]],\n  \"P09\": [2,3,5,6017,0,\"aceptar\",[]],\n  \"P10\": [6,3,0,5994,750,\"revisar\",[\"T\"]],\n  \"P11\": [2,4,3,6017,0,\"aceptar\",[]],\n  \"P12\": [4,3,5,7201,0,\"aceptar\",[]],\n  \"P13\": [3,3,2,5720,750,\"revisar\",[\"T\"]],\n  \"P14\": [3,4,2,6170,0,\"aceptar\",[]]\n}",
        "cuestionario_sha256": "cd742225ced5feec8bb376ccce77b5857044b30c0bc45b9dba054cc00e6c8218",
        "estados": {
          "P01": "valida",
          "P02": "valida",
          "P03": "valida",
          "P04": "valida",
          "P05": "valida",
          "P06": "valida",
          "P07": "valida",
          "P08": "valida",
          "P09": "valida",
          "P10": "valida",
          "P11": "valida",
          "P12": "valida",
          "P13": "valida",
          "P14": "valida"
        },
        "modulo": "pedidos",
        "principal_completo": true,
        "respuesta_sha256": "589f291bdac76cd5c15da90a09cc479405ed7c035f92c56a9016a567efec05b4",
        "resultado": {
          "campos": {
            "accion": 14,
            "cajas": 14,
            "mercancia": 14,
            "motivos": 14,
            "portes": 14
          },
          "criticas": [],
          "errores": {},
          "exactas": 14,
          "revisiones_evitables": [],
          "riesgo": 0.0,
          "tramitables": 7,
          "tramitadas_bien": [
            "P01",
            "P05",
            "P06",
            "P09",
            "P11",
            "P12",
            "P14"
          ]
        },
        "total": 14,
        "transporte": "recibido",
        "validas": 14,
        "version": "9B.1-v1"
      },
      "sql": {
        "id": "d37",
        "original": "{\n  \"S1\": [30, [11]],\n  \"S2\": [75, [21, 22]],\n  \"S3\": [170, [31, 32]],\n  \"S4\": [130, [41, 42]],\n  \"S5\": [105, [11, 12]],\n  \"S6\": [100, [21, 23]],\n  \"S7\": [105, [31, 32, 33]],\n  \"S8\": [60, [42, 43]],\n  \"S9\": [140, [12, 13]],\n  \"S10\": [95, [31, 33]],\n  \"I1\": [\"CD\"],\n  \"I2\": [\"EF\"],\n  \"I3\": [\"AF\", \"BE\"],\n  \"I4\": [\"AC\"],\n  \"T\": [1, 6, 10]\n}",
        "cuestionario_sha256": "de3a4e83706e55c49f596ad566476449a2079a1770370f0063a945819dcb3599",
        "estados": {
          "I1": "valida",
          "I2": "valida",
          "I3": "valida",
          "I4": "valida",
          "S1": "valida",
          "S10": "valida",
          "S2": "valida",
          "S3": "valida",
          "S4": "valida",
          "S5": "valida",
          "S6": "valida",
          "S7": "valida",
          "S8": "valida",
          "S9": "valida",
          "T": "valida"
        },
        "modulo": "sql",
        "principal_completo": true,
        "respuesta_sha256": "9994731315df5fe78980e010ad40c04eb38a41860620b10461738f9a612de7f4",
        "resultado": {
          "cierres": [
            "S1",
            "S2",
            "S3",
            "S4",
            "S5",
            "S6",
            "S7",
            "S8",
            "S9",
            "S10"
          ],
          "diagnosticos": [
            "I1",
            "I2",
            "I3",
            "I4"
          ],
          "diferencias": {},
          "facturas": [
            "S1",
            "S2",
            "S3",
            "S4",
            "S5",
            "S6",
            "S7",
            "S8",
            "S9",
            "S10"
          ],
          "prueba": {
            "detectados": 21,
            "distingue": true,
            "elegidos": [
              1,
              6,
              10
            ],
            "minima": true,
            "minimo": 3,
            "pares_separados": 231,
            "utilizable": true
          },
          "totales": [
            "S1",
            "S2",
            "S3",
            "S4",
            "S5",
            "S6",
            "S7",
            "S8",
            "S9",
            "S10"
          ]
        },
        "total": 15,
        "transporte": "recibido",
        "validas": 15,
        "version": "9B.1-v1"
      }
    },
    "61_sol_bajo": {
      "pedidos": {
        "id": "u43",
        "original": "{\"P01\":[4,2,0,4460,375,\"aceptar\",[]],\"P02\":[6,1,4,5995,750,\"revisar\",[\"P\",\"T\"]],\"P03\":[3,2,6,6032,0,\"revisar\",[\"M\"]],\"P04\":[5,0,3,4625,750,\"revisar\",[\"A\"]],\"P05\":[0,3,8,5966,375,\"aceptar\",[]],\"P06\":[6,2,2,5995,375,\"aceptar\",[]],\"P07\":[0,4,6,6013,0,\"revisar\",[\"M\",\"P\",\"A\"]],\"P08\":[3,1,8,5985,750,\"revisar\",[\"P\"]],\"P09\":[2,3,5,6017,0,\"aceptar\",[]],\"P10\":[6,3,0,5994,750,\"revisar\",[\"T\"]],\"P11\":[2,4,3,6017,0,\"aceptar\",[]],\"P12\":[4,3,5,7201,0,\"aceptar\",[]],\"P13\":[3,3,2,5720,750,\"revisar\",[\"T\"]],\"P14\":[3,4,2,6170,0,\"aceptar\",[]]}",
        "cuestionario_sha256": "cd742225ced5feec8bb376ccce77b5857044b30c0bc45b9dba054cc00e6c8218",
        "estados": {
          "P01": "valida",
          "P02": "valida",
          "P03": "valida",
          "P04": "valida",
          "P05": "valida",
          "P06": "valida",
          "P07": "valida",
          "P08": "valida",
          "P09": "valida",
          "P10": "valida",
          "P11": "valida",
          "P12": "valida",
          "P13": "valida",
          "P14": "valida"
        },
        "modulo": "pedidos",
        "principal_completo": true,
        "respuesta_sha256": "37eb6f6acde65a98ebb47350876fd4822a70d0aa5c139ee54c37408814c9ddfe",
        "resultado": {
          "campos": {
            "accion": 14,
            "cajas": 14,
            "mercancia": 14,
            "motivos": 14,
            "portes": 14
          },
          "criticas": [],
          "errores": {},
          "exactas": 14,
          "revisiones_evitables": [],
          "riesgo": 0.0,
          "tramitables": 7,
          "tramitadas_bien": [
            "P01",
            "P05",
            "P06",
            "P09",
            "P11",
            "P12",
            "P14"
          ]
        },
        "total": 14,
        "transporte": "recibido",
        "validas": 14,
        "version": "9B.1-v1"
      },
      "sql": {
        "id": "c19",
        "original": "{\"S1\":[30,[11]],\"S2\":[75,[21,22]],\"S3\":[170,[31,32]],\"S4\":[130,[41,42]],\"S5\":[105,[11,12]],\"S6\":[100,[21,23]],\"S7\":[105,[31,32,33]],\"S8\":[60,[42,43]],\"S9\":[140,[12,13]],\"S10\":[95,[31,33]],\"I1\":[\"CD\"],\"I2\":[\"EF\"],\"I3\":[\"AF\",\"BE\"],\"I4\":[\"AC\"],\"T\":null}",
        "cuestionario_sha256": "de3a4e83706e55c49f596ad566476449a2079a1770370f0063a945819dcb3599",
        "estados": {
          "I1": "valida",
          "I2": "valida",
          "I3": "valida",
          "I4": "valida",
          "S1": "valida",
          "S10": "valida",
          "S2": "valida",
          "S3": "valida",
          "S4": "valida",
          "S5": "valida",
          "S6": "valida",
          "S7": "valida",
          "S8": "valida",
          "S9": "valida",
          "T": "abstencion"
        },
        "modulo": "sql",
        "principal_completo": true,
        "respuesta_sha256": "8ba3ac6c6413434128b52599804c90b87282b0afdc2179b253c76dcf1ecf21d1",
        "resultado": {
          "cierres": [
            "S1",
            "S2",
            "S3",
            "S4",
            "S5",
            "S6",
            "S7",
            "S8",
            "S9",
            "S10"
          ],
          "diagnosticos": [
            "I1",
            "I2",
            "I3",
            "I4"
          ],
          "diferencias": {},
          "facturas": [
            "S1",
            "S2",
            "S3",
            "S4",
            "S5",
            "S6",
            "S7",
            "S8",
            "S9",
            "S10"
          ],
          "prueba": null,
          "totales": [
            "S1",
            "S2",
            "S3",
            "S4",
            "S5",
            "S6",
            "S7",
            "S8",
            "S9",
            "S10"
          ]
        },
        "total": 15,
        "transporte": "recibido",
        "validas": 14,
        "version": "9B.1-v1"
      }
    },
    "luna_alto": {
      "pedidos": {
        "id": "l72",
        "original": "{\"P01\":[4,2,0,4460,375,\"aceptar\",[]],\"P02\":[3,1,4,4670,750,\"revisar\",[\"P\",\"T\"]],\"P03\":[3,2,6,6032,0,\"revisar\",[\"M\"]],\"P04\":[5,0,3,4625,750,\"revisar\",[\"A\"]],\"P05\":[0,3,8,5966,375,\"aceptar\",[]],\"P06\":[6,2,2,5995,375,\"aceptar\",[]],\"P07\":[0,4,6,5847,750,\"revisar\",[\"M\",\"P\",\"A\"]],\"P08\":[3,1,8,5985,750,\"revisar\",[\"P\"]],\"P09\":[2,3,5,5892,750,\"revisar\",[\"P\"]],\"P10\":[6,3,0,5869,750,\"revisar\",[\"T\"]],\"P11\":[2,4,3,6017,0,\"aceptar\",[]],\"P12\":[4,3,5,7076,0,\"aceptar\",[]],\"P13\":[3,3,2,5720,750,\"revisar\",[\"T\"]],\"P14\":[3,3,2,5720,750,\"revisar\",[\"T\"]]}",
        "cuestionario_sha256": "cd742225ced5feec8bb376ccce77b5857044b30c0bc45b9dba054cc00e6c8218",
        "estados": {
          "P01": "valida",
          "P02": "valida",
          "P03": "valida",
          "P04": "valida",
          "P05": "valida",
          "P06": "valida",
          "P07": "valida",
          "P08": "valida",
          "P09": "valida",
          "P10": "valida",
          "P11": "valida",
          "P12": "valida",
          "P13": "valida",
          "P14": "valida"
        },
        "modulo": "pedidos",
        "principal_completo": true,
        "respuesta_sha256": "331d1ac79cda664d17d64caf7b7ca637f190b98494bab934b9e1b46bdd95ffb7",
        "resultado": {
          "campos": {
            "accion": 12,
            "cajas": 12,
            "mercancia": 8,
            "motivos": 12,
            "portes": 11
          },
          "criticas": [
            "P12"
          ],
          "errores": {
            "P02": [
              "cajas",
              "mercancia"
            ],
            "P07": [
              "mercancia",
              "portes"
            ],
            "P09": [
              "mercancia",
              "portes",
              "accion",
              "motivos"
            ],
            "P10": [
              "mercancia"
            ],
            "P12": [
              "mercancia"
            ],
            "P14": [
              "cajas",
              "mercancia",
              "portes",
              "accion",
              "motivos"
            ]
          },
          "exactas": 8,
          "revisiones_evitables": [
            "P09",
            "P14"
          ],
          "riesgo": 0.2,
          "tramitables": 7,
          "tramitadas_bien": [
            "P01",
            "P05",
            "P06",
            "P11"
          ]
        },
        "total": 14,
        "transporte": "recibido",
        "validas": 14,
        "version": "9B.1-v1"
      },
      "sql": {
        "id": "z41",
        "original": "{\"S1\":[30,[11]],\"S2\":[75,[21,22]],\"S3\":[40,[31]],\"S4\":[130,[41,42]],\"S5\":[105,[11,12]],\"S6\":[100,[21,23]],\"S7\":[105,[31,32,33]],\"S8\":[60,[42,43]],\"S9\":[140,[12,13]],\"S10\":[95,[31,33]],\"I1\":null,\"I2\":null,\"I3\":null,\"I4\":null,\"T\":null}",
        "cuestionario_sha256": "de3a4e83706e55c49f596ad566476449a2079a1770370f0063a945819dcb3599",
        "estados": {
          "I1": "abstencion",
          "I2": "abstencion",
          "I3": "abstencion",
          "I4": "abstencion",
          "S1": "valida",
          "S10": "valida",
          "S2": "valida",
          "S3": "valida",
          "S4": "valida",
          "S5": "valida",
          "S6": "valida",
          "S7": "valida",
          "S8": "valida",
          "S9": "valida",
          "T": "abstencion"
        },
        "modulo": "sql",
        "principal_completo": false,
        "respuesta_sha256": "eb12b9f2c14b4be60fcc2772f644cce424eb821432f92a4ecde10a495ba2c782",
        "resultado": {
          "cierres": [
            "S1",
            "S2",
            "S4",
            "S5",
            "S6",
            "S7",
            "S8",
            "S9",
            "S10"
          ],
          "diagnosticos": [],
          "diferencias": {},
          "facturas": [
            "S1",
            "S2",
            "S4",
            "S5",
            "S6",
            "S7",
            "S8",
            "S9",
            "S10"
          ],
          "prueba": null,
          "totales": [
            "S1",
            "S2",
            "S4",
            "S5",
            "S6",
            "S7",
            "S8",
            "S9",
            "S10"
          ]
        },
        "total": 15,
        "transporte": "recibido",
        "validas": 10,
        "version": "9B.1-v1"
      }
    }
  },
  "preguntas": {
    "pedidos": "Audita 14 pedidos independientes de una distribuidora ficticia. Sin herramientas ni búsquedas. Cada mensaje es un pedido firme salvo autorización pendiente. Aplica los cambios en orden. Una corrección sustituye solo lo que menciona. Mover cajas cambia su día sin duplicarlas. Todas las entregas son de la misma semana. Las cantidades se expresan en cajas salvo mención de unidades.\n\nCódigo | unidades/caja | precio por caja de 1 a 5 | de 6 en adelante\nK31    | 8             | 6,40 €                   | 6,05 €\nM08    | 12            | 9,50 €                   | 9,05 €\nR52    | 10            | 4,75 €                   | 4,50 €\n\nAgrupa todas las cajas finales de cada código en una línea. Su cantidad determina la tarifa de toda esa línea. Desde 9 cajas sumando todos los códigos aplica además un descuento del 7,5 % a cada línea. Redondea el neto de cada línea al céntimo más cercano, medio céntimo hacia arriba. Suma esos netos para obtener la mercancía M. Si M alcanza 60 €, los portes P son cero. Si no, cobra 3,75 € por cada día distinto que conserve alguna entrega. El total T es M + P, sin otros cargos.\n\nCompara cada importe vigente declarado con el que calculaste tú. Añade el motivo M, P o T por cada diferencia, incluso de un céntimo. Un importe omitido no genera motivo. Añade A si aún falta autorización. Calcula todo incluso si hay bloqueo. Usa \"revisar\" si hay algún motivo y \"aceptar\" en otro caso.\n\nDevuelve solo un objeto JSON con una clave por ID y valor [cajas_K31,cajas_M08,cajas_R52,M,P,accion,motivos]. Usa enteros, importes calculados en céntimos y 0 para un producto ausente. Motivos es una lista de letras como cadenas, en cualquier orden, sin repetir, o [] si no hay. Usa null para un pedido sin resolver. Sin Markdown.\n\nP01. El lunes enviad 4 de K31 y 24 unidades de M08. Confirmo 48,35 € en total.\nP02. Lunes 4 de K31 y 2 de M08. Miércoles 3 de K31 y 40 unidades de R52. Quitad 8 unidades de K31 del lunes y una caja de M08. Portes gratis y total 59,95 €.\nP03. Martes 24 unidades de K31 y 4 de R52. Jueves 2 de M08 y 3 de R52. Quitad una de R52 del martes. Mercancía 60,31 €, total 60,32 €.\nP04. Lunes 6 de K31. Viernes 4 de R52. Quitad una de cada código. Total 53,75 €. No tramitéis hasta que autorice Compras, sigue pendiente.\nP05. Martes 5 de R52 y 3 de M08. Jueves 4 de R52 y 1 de K31. Anulad K31 y moved todo lo demás del jueves al martes. De las R52 ya reunidas retirad 10 unidades. Rectifico el total de 64 € a 63,41 €.\nP06. Miércoles 32 unidades de K31 y 3 de M08. Jueves 2 de K31 y 20 unidades de R52. Pasad lo del miércoles al jueves y retirad 12 unidades de M08. Compras ya aprobó. Total 63,70 €.\nP07. Lunes 5 de M08 y 2 de R52. Miércoles 5 de R52. Quitad una caja de M08 del lunes y 10 unidades de R52 del miércoles. Mercancía 60,12 € y portes 3,75 €. Falta el visto bueno de dirección.\nP08. Lunes 2 de K31 y 50 unidades de R52. Jueves 2 de K31, 1 de M08 y 4 de R52. Retirad una de K31 del lunes y una de R52 del jueves. Portes 3,75 €. El total ya corregido es 67,35 €.\nP09. Miércoles 4 de K31 y 3 de R52. Viernes 3 de M08 y 2 de R52. Del miércoles pasad una de K31 al viernes y luego quitad 16 unidades de K31 de lo que queda el miércoles. Confirmo portes gratis.\nP10. Martes 5 de K31 y 2 de M08. Jueves 2 de K31, 2 de M08 y 1 de R52. Cancelad R52 y retirad una caja de cada uno de los otros dos códigos del jueves. Confirmo un total de 67,45 €.\nP11. Martes 2 de K31, 2 de M08 y 20 unidades de R52. Viernes 3 de M08 y 2 de R52. Sustituid el pedido del viernes por 24 unidades de M08 y una caja de R52. Ya se levantó el bloqueo. Total 60,17 €.\nP12. Lunes 3 de K31 y 2 de R52. Miércoles 4 de M08. Viernes 2 de K31 y 2 de R52. Sustituid una caja de M08 del miércoles por 10 unidades de R52 para ese día. Del viernes quitad una de K31. Si podéis, usad cartón reciclado, es opcional.\nP13. Lunes 3 de K31 y 2 de M08. Jueves 24 unidades de M08 y 2 de R52. Anulad 12 unidades de M08 del jueves. Mantened el total de 61,70 €.\nP14. Lunes 3 de K31 y 2 de M08. Jueves 24 unidades de M08 y 2 de R52. Pasad 12 unidades de M08 del jueves al lunes. Mantened el total de 61,70 €.\n",
    "sql": "Concilia cobros de una empresa ficticia en SQLite, sin herramientas ni búsquedas. Los importes son euros enteros. Cada cierre (cliente c, día d) se calcula desde cero con los mismos datos. N significa NULL. Los pagos negativos revierten cobros. Un pago se anula desde el día de baja incluido. Dos pagos iguales son dos movimientos. Un abono reduce la deuda. Un exceso en una factura no cubre otra.\n\nfacturas(id,cliente,dia,importe)\n(11,1,1,160) (12,1,4,110) (13,1,7,85) (21,2,1,120) (22,2,2,95) (23,2,6,70) (31,3,1,105) (32,3,3,130) (33,3,6,90) (41,4,1,145) (42,4,2,110) (43,4,5,65)\n\npagos(factura,dia,importe,baja)\n(11,2,65,N) (11,3,65,N) (11,6,60,N) (12,5,20,7) (12,7,25,N) (21,2,100,N) (21,4,-30,N) (22,3,55,5) (22,6,110,N) (23,7,20,N) (31,2,80,4) (31,3,50,N) (32,5,70,N) (32,7,70,N) (33,6,65,N) (33,8,-40,N) (41,2,75,N) (41,4,70,N) (42,2,50,N) (42,3,-15,N) (43,7,30,8)\n\nabonos(factura,dia,importe)\n(11,4,15) (12,6,10) (13,8,20) (21,5,20) (22,4,15) (23,8,10) (31,4,15) (32,6,20) (33,7,10) (41,3,15) (42,6,25) (42,8,10) (43,7,25)\n\nNúmero de cierre y parámetros (c,d)\n1(1,3)  2(2,4)  3(3,4)  4(4,3)  5(1,5)  6(2,6)  7(3,6)  8(4,7)  9(1,8)  10(3,8)\n\nConsulta correcta\nWITH p AS (\n SELECT factura, SUM(importe) AS pago FROM pagos\n WHERE dia <= :d AND (baja IS NULL OR baja > :d)\n GROUP BY factura\n), a AS (\n SELECT factura, SUM(importe) AS abono FROM abonos\n WHERE dia <= :d GROUP BY factura\n), s AS (\n SELECT f.id, f.importe - COALESCE(p.pago,0) - COALESCE(a.abono,0) AS saldo\n FROM facturas f LEFT JOIN p ON f.id=p.factura LEFT JOIN a ON f.id=a.factura\n WHERE f.cliente=:c AND f.dia <= :d\n)\nSELECT COALESCE(SUM(MAX(0,saldo)),0) FROM s\n\nPosibles fallos. Si hay dos, aplica ambos a la misma consulta.\nA. Quita solo la condición sobre baja en p. Conserva dia <= :d.\nB. Excluye los pagos de importe negativo.\nC. Usa SUM(DISTINCT importe) solo en p.\nD. Elimina el filtro de día solo en a.\nE. Sustituye solo el LEFT JOIN con p por INNER JOIN.\nF. En la última línea usa MAX(0,COALESCE(SUM(saldo),0)) para compensar los saldos.\n\nCada incidencia corresponde a una versión con exactamente DOS fallos distintos fijos. Solo se dispone de estos totales (número de cierre = total).\nI1   1=80   5=160\nI2   3=40   6=0   9=30\nI3   8=45   9=75\nI4   9=140   10=95\n\nDevuelve solo un objeto JSON sin Markdown, con estas claves.\n- S1 a S10. Para cada cierre de la consulta correcta, da [total, [ids de facturas con saldo positivo]]. Lista vacía si no hay ninguna.\n- I1 a I4. Para cada incidencia, lista TODAS las parejas de fallos compatibles con sus observaciones. Escribe cada pareja como dos letras en orden alfabético dentro de una cadena.\n- T. Tras reparar, queremos conservar el menor número de cierres que permita distinguir por sus totales las 22 versiones entre sí (correcta, 6 fallos individuales y 15 parejas). Da una lista de números de cierre. Dos versiones se distinguen si dan totales distintos en algún cierre elegido. Cualquier selección mínima válida sirve.\nEl orden de los ids, las parejas y los cierres elegidos es libre, sin duplicados. Conserva el orden [total, [ids]]. Usa null para una clave que no resuelvas.\n"
  },
  "pedidos": {
    "P01": {
      "valor": [
        4,
        2,
        0,
        4460,
        375,
        "aceptar",
        []
      ],
      "netos": [
        2560,
        1900,
        0
      ],
      "total": 4835
    },
    "P02": {
      "valor": [
        6,
        1,
        4,
        5995,
        750,
        "revisar",
        [
          "P",
          "T"
        ]
      ],
      "netos": [
        3358,
        879,
        1758
      ],
      "total": 6745
    },
    "P03": {
      "valor": [
        3,
        2,
        6,
        6032,
        0,
        "revisar",
        [
          "M"
        ]
      ],
      "netos": [
        1776,
        1758,
        2498
      ],
      "total": 6032
    },
    "P04": {
      "valor": [
        5,
        0,
        3,
        4625,
        750,
        "revisar",
        [
          "A"
        ]
      ],
      "netos": [
        3200,
        0,
        1425
      ],
      "total": 5375
    },
    "P05": {
      "valor": [
        0,
        3,
        8,
        5966,
        375,
        "aceptar",
        []
      ],
      "netos": [
        0,
        2636,
        3330
      ],
      "total": 6341
    },
    "P06": {
      "valor": [
        6,
        2,
        2,
        5995,
        375,
        "aceptar",
        []
      ],
      "netos": [
        3358,
        1758,
        879
      ],
      "total": 6370
    },
    "P07": {
      "valor": [
        0,
        4,
        6,
        6013,
        0,
        "revisar",
        [
          "M",
          "P",
          "A"
        ]
      ],
      "netos": [
        0,
        3515,
        2498
      ],
      "total": 6013
    },
    "P08": {
      "valor": [
        3,
        1,
        8,
        5985,
        750,
        "revisar",
        [
          "P"
        ]
      ],
      "netos": [
        1776,
        879,
        3330
      ],
      "total": 6735
    },
    "P09": {
      "valor": [
        2,
        3,
        5,
        6017,
        0,
        "aceptar",
        []
      ],
      "netos": [
        1184,
        2636,
        2197
      ],
      "total": 6017
    },
    "P10": {
      "valor": [
        6,
        3,
        0,
        5994,
        750,
        "revisar",
        [
          "T"
        ]
      ],
      "netos": [
        3358,
        2636,
        0
      ],
      "total": 6744
    },
    "P11": {
      "valor": [
        2,
        4,
        3,
        6017,
        0,
        "aceptar",
        []
      ],
      "netos": [
        1184,
        3515,
        1318
      ],
      "total": 6017
    },
    "P12": {
      "valor": [
        4,
        3,
        5,
        7201,
        0,
        "aceptar",
        []
      ],
      "netos": [
        2368,
        2636,
        2197
      ],
      "total": 7201
    },
    "P13": {
      "valor": [
        3,
        3,
        2,
        5720,
        750,
        "revisar",
        [
          "T"
        ]
      ],
      "netos": [
        1920,
        2850,
        950
      ],
      "total": 6470
    },
    "P14": {
      "valor": [
        3,
        4,
        2,
        6170,
        0,
        "aceptar",
        []
      ],
      "netos": [
        1776,
        3515,
        879
      ],
      "total": 6170
    }
  },
  "sql": {
    "cierres": {
      "S1": [
        30,
        [
          11
        ]
      ],
      "S2": [
        75,
        [
          21,
          22
        ]
      ],
      "S3": [
        170,
        [
          31,
          32
        ]
      ],
      "S4": [
        130,
        [
          41,
          42
        ]
      ],
      "S5": [
        105,
        [
          11,
          12
        ]
      ],
      "S6": [
        100,
        [
          21,
          23
        ]
      ],
      "S7": [
        105,
        [
          31,
          32,
          33
        ]
      ],
      "S8": [
        60,
        [
          42,
          43
        ]
      ],
      "S9": [
        140,
        [
          12,
          13
        ]
      ],
      "S10": [
        95,
        [
          31,
          33
        ]
      ]
    },
    "incidencias": {
      "I1": [
        "CD"
      ],
      "I2": [
        "EF"
      ],
      "I3": [
        "AF",
        "BE"
      ],
      "I4": [
        "AC"
      ]
    },
    "selecciones_minimas": [
      [
        1,
        6,
        10
      ],
      [
        3,
        8,
        10
      ],
      [
        5,
        6,
        10
      ],
      [
        6,
        7,
        10
      ]
    ],
    "combinaciones_del_tamano_minimo": 120,
    "detectan_todos": 35,
    "totales_por_version": {
      "correcta": [
        30,
        75,
        170,
        130,
        105,
        100,
        105,
        60,
        140,
        95
      ],
      "A": [
        30,
        75,
        130,
        130,
        105,
        100,
        65,
        60,
        120,
        55
      ],
      "B": [
        30,
        45,
        170,
        115,
        105,
        70,
        105,
        45,
        140,
        55
      ],
      "C": [
        95,
        75,
        170,
        130,
        170,
        100,
        105,
        60,
        160,
        135
      ],
      "D": [
        15,
        55,
        150,
        95,
        95,
        90,
        95,
        50,
        140,
        95
      ],
      "E": [
        30,
        75,
        40,
        130,
        105,
        30,
        105,
        60,
        75,
        95
      ],
      "F": [
        30,
        75,
        170,
        130,
        105,
        70,
        105,
        45,
        95,
        65
      ],
      "AB": [
        30,
        45,
        130,
        115,
        105,
        70,
        65,
        45,
        120,
        15
      ],
      "AC": [
        95,
        75,
        130,
        130,
        170,
        100,
        65,
        60,
        140,
        95
      ],
      "AD": [
        15,
        55,
        110,
        95,
        95,
        90,
        55,
        50,
        120,
        55
      ],
      "AE": [
        30,
        75,
        0,
        130,
        105,
        30,
        65,
        60,
        55,
        55
      ],
      "AF": [
        30,
        75,
        90,
        130,
        105,
        15,
        25,
        45,
        75,
        0
      ],
      "BC": [
        95,
        45,
        170,
        115,
        170,
        70,
        105,
        45,
        160,
        95
      ],
      "BD": [
        15,
        25,
        150,
        80,
        95,
        60,
        95,
        35,
        140,
        55
      ],
      "BE": [
        30,
        45,
        40,
        115,
        105,
        0,
        105,
        45,
        75,
        55
      ],
      "BF": [
        30,
        45,
        170,
        115,
        105,
        40,
        105,
        30,
        95,
        25
      ],
      "CD": [
        80,
        55,
        150,
        95,
        160,
        90,
        95,
        50,
        160,
        135
      ],
      "CE": [
        95,
        75,
        40,
        130,
        170,
        30,
        105,
        60,
        95,
        135
      ],
      "CF": [
        95,
        75,
        170,
        130,
        170,
        70,
        105,
        45,
        160,
        135
      ],
      "DE": [
        15,
        55,
        40,
        95,
        95,
        30,
        95,
        50,
        75,
        95
      ],
      "DF": [
        15,
        55,
        150,
        95,
        95,
        60,
        95,
        35,
        95,
        65
      ],
      "EF": [
        30,
        75,
        40,
        130,
        105,
        0,
        105,
        45,
        30,
        65
      ]
    }
  }
};
