/*
 * EJERCICIO 3 — Lista de tareas
 * Enunciado: Permite agregar tareas, marcarlas como completadas y eliminarlas.
 * Conceptos: TextInput, FlatList, estado con arreglos (inmutabilidad), keyExtractor.
 */
import React, { useState } from 'react';
import { View, Text, TextInput, TouchableOpacity, FlatList, StyleSheet } from 'react-native';

export default function Ejercicio03() {
  const [texto, setTexto] = useState('');
  const [tareas, setTareas] = useState([]);

  const agregar = () => {
    if (!texto.trim()) return;
    setTareas((prev) => [...prev, { id: Date.now().toString(), titulo: texto.trim(), hecha: false }]);
    setTexto('');
  };

  const alternar = (id) =>
    setTareas((prev) => prev.map((t) => (t.id === id ? { ...t, hecha: !t.hecha } : t)));

  const eliminar = (id) => setTareas((prev) => prev.filter((t) => t.id !== id));

  return (
    <View style={styles.contenedor}>
      <View style={styles.fila}>
        <TextInput
          style={styles.input}
          placeholder="Nueva tarea..."
          value={texto}
          onChangeText={setTexto}
          onSubmitEditing={agregar}
        />
        <TouchableOpacity style={styles.boton} onPress={agregar}>
          <Text style={styles.botonTexto}>Agregar</Text>
        </TouchableOpacity>
      </View>

      <FlatList
        data={tareas}
        keyExtractor={(item) => item.id}
        ListEmptyComponent={<Text style={styles.vacio}>No hay tareas todavía</Text>}
        renderItem={({ item }) => (
          <View style={styles.tarea}>
            <TouchableOpacity style={{ flex: 1 }} onPress={() => alternar(item.id)}>
              <Text style={[styles.tareaTexto, item.hecha && styles.hecha]}>{item.titulo}</Text>
            </TouchableOpacity>
            <TouchableOpacity onPress={() => eliminar(item.id)}>
              <Text style={styles.borrar}>🗑️</Text>
            </TouchableOpacity>
          </View>
        )}
      />
    </View>
  );
}

const styles = StyleSheet.create({
  contenedor: { flex: 1, padding: 16 },
  fila: { flexDirection: 'row', marginBottom: 16 },
  input: { flex: 1, backgroundColor: '#fff', borderRadius: 8, paddingHorizontal: 12, marginRight: 8 },
  boton: { backgroundColor: '#0a84ff', paddingHorizontal: 16, justifyContent: 'center', borderRadius: 8 },
  botonTexto: { color: '#fff', fontWeight: '600' },
  tarea: { flexDirection: 'row', backgroundColor: '#fff', padding: 14, borderRadius: 8, marginBottom: 8, alignItems: 'center' },
  tareaTexto: { fontSize: 16 },
  hecha: { textDecorationLine: 'line-through', color: '#999' },
  borrar: { fontSize: 18, marginLeft: 12 },
  vacio: { textAlign: 'center', color: '#888', marginTop: 32 },
});
