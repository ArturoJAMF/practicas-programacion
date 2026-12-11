/*
 * EJERCICIO 5 — Buscador con FlatList
 * Enunciado: Muestra una lista de productos y filtra en tiempo real
 * según el texto escrito.
 * Conceptos: FlatList, filtrado, useMemo.
 */
import React, { useState, useMemo } from 'react';
import { View, Text, TextInput, FlatList, StyleSheet } from 'react-native';

const PRODUCTOS = [
  { id: '1', nombre: 'Audífonos Bluetooth', precio: 349 },
  { id: '2', nombre: 'Cargador USB-C', precio: 199 },
  { id: '3', nombre: 'Funda para celular', precio: 99 },
  { id: '4', nombre: 'Lámpara LED', precio: 259 },
  { id: '5', nombre: 'Mouse inalámbrico', precio: 279 },
  { id: '6', nombre: 'Soporte para laptop', precio: 389 },
  { id: '7', nombre: 'Teclado mecánico', precio: 899 },
];

export default function Ejercicio05() {
  const [busqueda, setBusqueda] = useState('');

  const filtrados = useMemo(
    () => PRODUCTOS.filter((p) => p.nombre.toLowerCase().includes(busqueda.toLowerCase())),
    [busqueda]
  );

  return (
    <View style={styles.contenedor}>
      <TextInput style={styles.input} placeholder="Buscar producto..." value={busqueda} onChangeText={setBusqueda} />
      <FlatList
        data={filtrados}
        keyExtractor={(i) => i.id}
        ListEmptyComponent={<Text style={styles.vacio}>Sin resultados</Text>}
        renderItem={({ item }) => (
          <View style={styles.item}>
            <Text style={styles.nombre}>{item.nombre}</Text>
            <Text style={styles.precio}>${item.precio} MXN</Text>
          </View>
        )}
      />
    </View>
  );
}

const styles = StyleSheet.create({
  contenedor: { flex: 1, padding: 16 },
  input: { backgroundColor: '#fff', borderRadius: 8, padding: 12, marginBottom: 12 },
  item: { backgroundColor: '#fff', padding: 14, borderRadius: 8, marginBottom: 8, flexDirection: 'row', justifyContent: 'space-between' },
  nombre: { fontSize: 16 },
  precio: { fontWeight: '600', color: '#2e7d32' },
  vacio: { textAlign: 'center', color: '#888', marginTop: 24 },
});
