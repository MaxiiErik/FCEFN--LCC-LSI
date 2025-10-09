void ordena (puntero cab) 
{ 
    puntero k, cota, p;
    int aux;
    cota = NULL;
    k = NULL;
    while (k != cab)
    {
        k = cab;
        p = cab;
        while (p->sig != cota)
        {
            if (p->nro > p->sig->nro)
            {
                aux = p->sig->nro;
                p->sig->nro = p->nro;
                p->nro = aux;
                k = p;
            };
            p = p->sig;
        }
    cota = k->sig;
    }
}