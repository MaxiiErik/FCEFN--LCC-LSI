void insertarAdentro (puntero &xp, int xnum)
{ 
    puntero p, nuevo, anterior;
    nuevo =(puntero) malloc(sizeof(struct nodo));
    nuevo->nro=xnum;
    if (xp == NULL) /* caso 1: la lista está vacía */
        {
            xp = nuevo;
            nuevo->sig = NULL;
        }
    else
        if (xp->nro == nuevo->nro) /* caso 2: la inserción debe hacerse al comienzo */
        { 
            nuevo->sig = xp;
            xp=nuevo;
        }
    else
    { 
        p = xp; /* resguarda a xp de las siguientes modificaciones */
        anterior=xp; /* caso 3: la inserción debe hacerse adentro o al final */
        while ( (p != NULL) && (nuevo->nro > p->nro))
        { 
            anterior = p;
            p = p->sig;
        }
        anterior->sig = nuevo;
        nuevo->sig = p;
        printf("\n El elemento ha sido insertado en el lugar que corresponde");
    }
}

void main (void)
{
    int num;
    puntero cabeza;
    crear(cabeza);
    insertar (cabeza); 
    printf("ingrese número que desea agregar");
    scanf("%d", &num);
    insertarAdentro (cabeza, num);
}