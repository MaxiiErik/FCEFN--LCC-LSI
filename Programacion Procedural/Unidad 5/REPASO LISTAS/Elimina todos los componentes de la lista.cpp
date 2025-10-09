void elimina (puntero & cab)
{
    puntero p;
    while ( cab != NULL )
    {
        p = cab;
        cab = cab->sig;
        free (p);
    }
    return;
}
