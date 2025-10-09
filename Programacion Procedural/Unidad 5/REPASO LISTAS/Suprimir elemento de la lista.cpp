void suprimir (puntero &cab){
    puntero anterior,p;
    int dato;
    printf("Ingrese el numero a suprimir");
    scanf("%d",&dato);
    if (can->nro==dato)
    {
        p=cab;
        cab=cab->sig;
        free(p)//elimmina de la cabeza de la lista

    }
    else
    {
        p=cab;
        anterior=cab;
        while ((p!=NULL) && (p->nro!=dato))
        {
            anterior=p;
            p=p->sig

        }
        if (p!=NULL)
        {
            anterior->sig=p->sig;
            free(p);
            printf("El numero fue eliminado de la lista")

        }
        else
        {
            printf("No se encuentra el numero en la lista");
    
        }
        
        
        
    }
    
    
}