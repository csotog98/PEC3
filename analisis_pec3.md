# Análisis de la PEC3

Antes de empezar a mirar los datos en detalle, me apunté tres preguntas básicas: si cancela más la gente de Portugal que la de fuera, si eso cambia entre City Hotel y Resort Hotel, y si la antelación de la reserva influye. Al principio pensé que los locales cancelaban más porque igual reservan con menos compromiso o cambian de planes a última hora.

Con el script base de R vi que los datos ya venían con bastante limpieza hecha. Se quitan reservas con valores raros en personas o noches, y se filtran precios extremos en adr. Esto ayuda a que los gráficos no se rompan, aunque también cambia el total respecto al csv original. Lo mismo pasa con los nulos en country, que al final hay que dejarlos fuera para no liar las comparativas.

De lo que vi en los 6 gráficos, saqué cinco ideas posibles para estructurar la historia:

| Posible insight | Evidencia | Limitaciones | Decisión |
| :--- | :--- | :--- | :--- |
| Cancelación según origen | Gráficos 1 y 2 (`cancelaciones_local_vs_int.html` y `cancelaciones_top_paises.html`) | Hay nulos en country y puede influir si son agencias | Lo elijo como tema principal porque se entiende rápido |
| Origen por tipo de hotel | Gráfico 3 (`cancelaciones_hotel_origen.html`) | Mezcla tarifas, canales y época del año | Lo uso de apoyo para ver si el patrón se repite |
| Antelación y cancelación | Gráfico 4 (`cancelaciones_lead_time.html`) | Los tramos amplios tapan diferencias entre tipos de reserva | Lo pongo como contexto de evolución temporal |
| Cancelación por segmento | Gráfico 5 (`cancelaciones_segmento.html`) | No separa el tipo de depósito ni la política de cancelación | Lo añado para ver si el canal de reserva explica las diferencias |
| Distribución de la antelación | Gráfico 6 (`boxplot_lead_time.html`) | Hay muchos valores atípicos que dificultan la lectura rápida | Lo dejo como complemento técnico para ver la dispersión real del lead_time |

Mi idea principal al principio era simplemente decir que en Portugal se cancela más. Luego la cambié a que el origen marca diferencias, pero cambia según el tipo de hotel, el segmento de mercado y la antelación. Quedarse solo en el país me parecía demasiado simple.

En la parte de la web, hice un índice con enlaces a los seis gráficos y un poco de texto arriba. La verdad es que lo dejé así de simple sobre todo por falta de tiempo, aunque al menos se puede navegar bien y ver los porcentajes y distribuciones sin líos al pasar el ratón. También descarté meterme con el precio medio o con el tipo de estancia porque el propio script avisaba de que esas variables tenían fallos.

Como cierre, esto sirve para ver que el país por sí solo no lo explica todo y que habría que mirar más cosas como el canal de venta o el depósito antes de sacar conclusiones fuertes.