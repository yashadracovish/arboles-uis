
# consulta que son los arboles de huffman

el arbol de huffman son los arboles binarios obtimos que son usados para generar codigos de longitud variable que permiten comprimir datos de manera eficiente segun la frecuencia que tenga los simbolos es decir se utiliza para el metodo de compresion sin perdida donde cada simbolo del alfateto se representa como la hoja de un arbol y los codigos binarios se asignan siguiendo el camino desde la raiz hasta cada hoja (usando un 0 para la rama izquierda y un 1 para la rama derecha)

//como se construye un arbol//
la construccion de los arboles se  basan en 5 fases (inicializacion,seleccion de nodos,fusion,repeticion y asignasion de codigo)

donde se crea el nodo para cada simbolo con su frecuencia de aparicion.

se eligen los 2 nodos con mayor frecuenciase combina el nodo cuya frecuencia es la suma de los dos nodos relacionado convirtiendose en la raiz de un sub arbol

se repite hasta que los nodos se fucionen en un unico arbol completo

y por ultimo se asigna 0 a la rama izqueirda y 1 a la derecha generando codigos prefijoz que garantizan la codigicacion unicas


//propiedades y aplicaciones//
codigo prefijo: es decir ningun codigo es prefijo de otro lo que evita las ambiguedades a la hora de decodificar

longitud de ruta ponderada o wpl: la suma de las longitudes de los caminos desde la raiz hasta cada una de las hojas multiplicada por la frecuencia del simbolo es minima lo que asegura una decodificacion eficiente

uso practico: se suele aplicar en la compresion de archivos y datos como los archivos zip y rar algunos de los mejores ejemplos es la compresion de winrall