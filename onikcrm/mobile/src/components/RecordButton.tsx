import React, { useEffect, useRef, useState } from 'react'
import { Audio } from 'expo-av'
import { TouchableOpacity, Text } from 'react-native'

export default function RecordButton({ onStop }: { onStop: (uri: string, duration: number)=>void }){
  const [recording, setRecording] = useState<Audio.Recording | null>(null)

  const start = async () => {
    const { status } = await Audio.requestPermissionsAsync()
    if(status !== 'granted') return
    await Audio.setAudioModeAsync({ allowsRecordingIOS: true, playsInSilentModeIOS: true })
    const rec = new Audio.Recording()
    await rec.prepareToRecordAsync(Audio.RecordingOptionsPresets.HIGH_QUALITY)
    await rec.startAsync()
    setRecording(rec)
  }
  const stop = async () => {
    if(!recording) return
    await recording.stopAndUnloadAsync()
    const uri = recording.getURI()!
    const status = await recording.getStatusAsync()
    onStop(uri, Math.floor((status.durationMillis||0)/1000))
    setRecording(null)
  }

  return (
    <TouchableOpacity onPress={recording? stop : start} style={{ backgroundColor:'#111', padding:16, borderRadius:12 }}>
      <Text style={{ color:'#fff', fontWeight:'700' }}>{recording? 'Stop' : 'Record'}</Text>
    </TouchableOpacity>
  )
}
