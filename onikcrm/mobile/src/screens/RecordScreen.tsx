import React, { useState } from 'react'
import { View, Text, Button, Alert } from 'react-native'
import * as FileSystem from 'expo-file-system'
import RecordButton from '../components/RecordButton'

const API = process.env.EXPO_PUBLIC_API_URL!

export default function RecordScreen({ navigation }: any){
  const [meetingId, setMeetingId] = useState<string | null>(null)

  const upload = async (uri: string) => {
    const file = await FileSystem.readAsStringAsync(uri, { encoding: FileSystem.EncodingType.Base64 })
    const resp = await fetch(`${API}/v1/upload/audio`, {
      method: 'POST',
      headers: { 'Content-Type': 'multipart/form-data' },
      body: createFormData(uri)
    })
    const json = await resp.json()
    setMeetingId(json.meeting_id)
    await fetch(`${API}/v1/meetings/${json.meeting_id}/process`, { method: 'POST' })
    Alert.alert('Processing started', 'Open the meeting to view results soon.')
    navigation.navigate('Meeting', { id: json.meeting_id })
  }

  const createFormData = (uri: string) => {
    const form = new FormData()
    const name = uri.split('/').pop()||'recording.m4a'
    form.append('file', { uri, name, type: 'audio/m4a' } as any)
    return form
  }

  return (
    <View style={{ padding: 24, gap: 16 }}>
      <Text>Record and upload a meeting</Text>
      <RecordButton onStop={(uri)=> upload(uri)} />
      {meetingId && <Button title='Open Meeting' onPress={()=> navigation.navigate('Meeting', { id: meetingId })} />}
    </View>
  )
}
