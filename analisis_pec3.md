# Análisis de la PEC3

Antes de empezar a mirar los datos en detalle, me apunté tres preguntas básicas: si cancela más la gente de Portugal que la de fuera, si eso cambia entre City Hotel y Resort Hotel, y si la antelación de la reserva influye. Al principio pensé que los locales cancelaban más porque igual reservan con menos compromiso o cambian de planes a última hora.

Con el script base de R vi que los datos ya venían con bastante limpieza hecha. Se quitan reservas con valores raros en personas o noches, y se filtran precios extremos en adr. Esto ayuda a que los gráficos no se rompan, aunque también cambia el total respecto al csv original. Lo mismo pasa con los nulos en country, que al final hay que dejarlos fuera para no liar las comparativas.

De lo que vi en los gráficos, saqué tres ideas posibles:

| Posible insight | Evidencia | Limitaciones | Decisión |
| :--- | :--- | :--- | :--- |
| Cancelación según origen | Gráficos 1 y 2 | Hay nulos en country y puede influir si son agencias | Lo elijo como tema principal porque se entiende rápido |
| Origen por tipo de hotel | Gráfico 3 | Mezcla tarifas, canales y época del año | Lo uso de apoyo para ver si el patrón se repite |
| Antelación y cancelación | Gráfico 4 | Los tramos amplios tapan diferencias entre tipos de reserva | Lo pongo al final como contexto |

Mi idea principal al principio era simplemente decir que en Portugal se cancela más. Luego la cambié a que el origen marca diferencias, pero cambia según el tipo de hotel y la antelación. Quedarse solo en el país me parecía demasiado simple.

En la parte de la web, hice un índice con enlaces a los cuatro gráficos y un poco de texto arriba. La verdad es que lo dejé así de simple sobre todo por falta de tiempo, aunque al menos se puede navegar bien y ver los porcentajes sin líos al pasar el ratón. También descarté meterme con el precio medio o con el tipo de estancia porque el propio script avisaba de que esas variables tenían fallos.

Como cierre, esto sirve para ver que el país por sí solo no lo explica todo y que habría que mirar más cosas como el canal de venta o el depósito antes de sacar conclusiones fuertes.
