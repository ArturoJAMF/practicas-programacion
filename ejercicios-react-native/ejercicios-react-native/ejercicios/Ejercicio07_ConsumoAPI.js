/*
 * EJERCICIO 7 — Consumo de una API REST
 * Enunciado: Obtén una lista de publicaciones desde JSONPlaceholder,
 * muestra un indicador de carga, manejo de errores y pull-to-refresh.
 * Conceptos: fetch, async/await, useEffect, ActivityIndicator, RefreshControl.
 */
import React, { useState, useEffect, useCallback } from 'react';
import { View, Text, FlatList, ActivityIndicator, RefreshControl, StyleSheet } from 'react-native';

const URL = 'https://jsonplaceholder.typicode.com/posts?_limit=20';

export default function Ejercicio07() {
  const [datos, setDatos] = useState([]);
  const [cargando, setCargando] = useState(true);
  const [refrescando, setRefrescando] = useState(false);
  const [error, setError] = useState(null);

  const cargar = useCallback(async () => {
    try {
      setError(null);
      const respuesta = await fetch(URL);
      if (!respuesta.ok) throw new Error(`HTTP ${respuesta.status}`);
      setDatos(await respuesta.json());
    } catch (e) {
      setError(e.message);
    } finally {
      setCargando(false);
      setRefrescando(false);
    }
  }, []);

  useEffect(() => { cargar(); }, [cargar]);

  if (cargando) return <ActivityIndicator size="large" style={{ flex: 1 }} />;
  if (error) return <Text style={styles.error}>Error: {error}</Text>;

  return (
    <FlatList
      contentContainerStyle={{ padding: 16 }}
      data={datos}
      keyExtractor={(i) => String(i.id)}
      refreshControl={
        <RefreshControl refreshing={refrescando} onRefresh={() => { setRefrescando(true); cargar(); }} />
      }
      renderItem={({ item }) => (
        <View style={styles.item}>
          <Text style={styles.titulo}>{item.title}</Text>
          <Text numberOfLines={2} style={styles.cuerpo}>{item.body}</Text>
        </View>
      )}
    />
  );
}

const styles = StyleSheet.create({
  item: { backgroundColor: '#fff', padding: 14, borderRadius: 8, marginBottom: 10 },
  titulo: { fontWeight: '600', marginBottom: 4 },
  cuerpo: { color: '#555' },
  error: { color: '#d9534f', textAlign: 'center', marginTop: 40 },
});
